import { NextRequest, NextResponse } from "next/server";
import { spawn } from "child_process";
import fs from "fs/promises";
import path from "path";
import os from "os";

export async function POST(req: NextRequest) {
  try {
    const formData = await req.formData();
    const file = formData.get("file") as File;
    const conversionType = formData.get("conversionType") as string;

    if (!file || !conversionType) {
      console.warn("[API /api/convert] Missing required request payload fields.");
      return NextResponse.json(
        { error: "File and conversionType are required" },
        { status: 400 }
      );
    }

    console.log(`[API /api/convert] Received request to convert '${file.name}' (${(file.size / 1024).toFixed(2)} KB) -> '${conversionType}'`);

    const buffer = Buffer.from(await file.arrayBuffer());
    
    // Create temporary directory for processing
    const tempDir = await fs.mkdtemp(path.join(os.tmpdir(), "doc-conv-"));
    const inputPath = path.join(tempDir, file.name);
    console.log(`[API /api/convert] Created temporary processing sandbox directory at: ${tempDir}`);
    
    // Determine output file extension and content-type
    let outExt = ".out";
    let contentType = "application/octet-stream";

    if (conversionType.endsWith("_to_pdf")) {
      outExt = ".pdf";
      contentType = "application/pdf";
    } else if (conversionType.endsWith("_to_docx")) {
      outExt = ".docx";
      contentType = "application/vnd.openxmlformats-officedocument.wordprocessingml.document";
    } else if (conversionType.endsWith("_to_html")) {
      outExt = ".html";
      contentType = "text/html";
    } else if (conversionType.endsWith("_to_md")) {
      outExt = ".md";
      contentType = "text/markdown";
    } else if (conversionType.endsWith("_to_txt")) {
      outExt = ".txt";
      contentType = "text/plain";
    } else if (conversionType.endsWith("_to_json")) {
      outExt = ".json";
      contentType = "application/json";
    } else if (conversionType.endsWith("_to_csv")) {
      outExt = ".csv";
      contentType = "text/csv";
    } else if (conversionType.endsWith("_to_xlsx")) {
      outExt = ".xlsx";
      contentType = "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet";
    } else if (conversionType.endsWith("_to_pptx")) {
      outExt = ".pptx";
      contentType = "application/vnd.openxmlformats-officedocument.presentationml.presentation";
    } else if (conversionType.startsWith("pdf_to_") && (conversionType.endsWith("_png") || conversionType.endsWith("_jpg") || conversionType.endsWith("_jpeg") || conversionType.endsWith("_webp"))) {
      outExt = ".zip";
      contentType = "application/zip";
    } else if (conversionType.endsWith("_to_png")) {
      outExt = ".png";
      contentType = "image/png";
    } else if (conversionType.endsWith("_to_jpg") || conversionType.endsWith("_to_jpeg")) {
      outExt = ".jpg";
      contentType = "image/jpeg";
    } else if (conversionType.endsWith("_to_webp")) {
      outExt = ".webp";
      contentType = "image/webp";
    } else if (conversionType.endsWith("_to_bmp")) {
      outExt = ".bmp";
      contentType = "image/bmp";
    } else if (conversionType.endsWith("_to_tiff")) {
      outExt = ".tiff";
      contentType = "image/tiff";
    } else if (conversionType.endsWith("_to_gif")) {
      outExt = ".gif";
      contentType = "image/gif";
    } else if (conversionType.endsWith("_to_ico")) {
      outExt = ".ico";
      contentType = "image/x-icon";
    } else if (conversionType.endsWith("_to_heic")) {
      outExt = ".heic";
      contentType = "image/heic";
    }

    const outputFilename = `${path.basename(file.name, path.extname(file.name))}_converted${outExt}`;
    const outputPath = path.join(tempDir, outputFilename);

    await fs.writeFile(inputPath, buffer);
    console.log(`[API /api/convert] Wrote upload stream buffer to filesystem at: ${inputPath}`);

    const scriptPath = path.join(process.cwd(), "scripts", "convert.py");
    console.log(`[API /api/convert] Launching Python subprocess: [python ${scriptPath} ${conversionType} ${inputPath} ${outputPath}]`);

    // Execute Python script
    const pyProcess = spawn("python", [
      scriptPath,
      conversionType,
      inputPath,
      outputPath,
    ], {
      env: {
        ...process.env,
        PYTHONIOENCODING: "utf-8",
      }
    });

    let pyOutput = "";
    let pyError = "";

    pyProcess.stdout.on("data", (data) => {
      const outputChunk = data.toString();
      pyOutput += outputChunk;
      console.log(`[Python Stdout]: ${outputChunk.trim()}`);
    });

    pyProcess.stderr.on("data", (data) => {
      const errorChunk = data.toString();
      pyError += errorChunk;
      console.warn(`[Python Stderr]: ${errorChunk.trim()}`);
    });

    const exitCode = await new Promise<number | null>((resolve, reject) => {
      pyProcess.on("close", (code) => {
        console.log(`[API /api/convert] Subprocess successfully exited with code: ${code}`);
        resolve(code);
      });
      pyProcess.on("error", (err) => {
        console.error(`[API /api/convert] Subprocess execution failed to spawn:`, err);
        reject(err);
      });
    });

    if (exitCode !== 0) {
      const fullErrorMsg = pyError || pyOutput || "Python script exited with non-zero code";
      console.error("[API /api/convert] Backend execution failed. stdout:", pyOutput);
      console.error("[API /api/convert] Backend execution failed. stderr:", pyError);
      await fs.rm(tempDir, { recursive: true, force: true });
      return NextResponse.json(
        { error: "Conversion failed.", details: fullErrorMsg },
        { status: 500 }
      );
    }

    // Read the converted file
    console.log(`[API /api/convert] Success detected. Reading converted artifact buffer from: ${outputPath}`);
    const convertedFileBuffer = await fs.readFile(outputPath);

    // Clean up temporary files
    await fs.rm(tempDir, { recursive: true, force: true });
    console.log(`[API /api/convert] Cleaned up processing sandbox directory: ${tempDir}`);

    // Send the file back to the client
    const response = new NextResponse(convertedFileBuffer);
    response.headers.set("Content-Disposition", `attachment; filename="${outputFilename}"`);
    response.headers.set("Content-Type", contentType);
    
    return response;

  } catch (error: any) {
    console.error("[API /api/convert] Uncaught exception occurred in API handler:", error);
    return NextResponse.json(
      { error: "Internal server error during conversion", details: error?.message || String(error) },
      { status: 500 }
    );
  }
}
