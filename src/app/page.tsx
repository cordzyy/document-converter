"use client";

import { useState, useMemo, useEffect } from "react";
import {
  Upload,
  FileDown,
  Loader2,
  FileText,
  ArrowRight,
  FileSpreadsheet,
  FileImage,
  Presentation,
  CheckCircle2,
  Sparkles,
  RefreshCw,
  FolderSync,
  ShieldCheck,
  Cpu,
  Zap,
  Info,
  Search,
  Check,
  X,
  FileCode,
  Layers,
  ArrowUpRight,
  Compass
} from "lucide-react";
import { toast } from "sonner";
import { Card, CardContent, CardDescription, CardFooter, CardHeader, CardTitle } from "@/components/ui/card";
import { Button } from "@/components/ui/button";
import { Label } from "@/components/ui/label";
import { Input } from "@/components/ui/input";
import { Select, SelectContent, SelectGroup, SelectItem, SelectLabel, SelectTrigger, SelectValue } from "@/components/ui/select";
import { Progress } from "@/components/ui/progress";

type ConversionOption = {
  value: string;
  label: string;
  category: string;
};

const CONVERSION_OPTIONS: Record<string, ConversionOption[]> = {
  csv: [
    { value: "csv_to_json", label: "JSON (.json)", category: "Spreadsheet" },
    { value: "csv_to_xlsx", label: "Excel (.xlsx)", category: "Spreadsheet" }
  ],
  xlsx: [
    { value: "xlsx_to_csv", label: "CSV (.csv)", category: "Spreadsheet" },
    { value: "xlsx_to_json", label: "JSON (.json)", category: "Spreadsheet" },
    { value: "xlsx_to_html", label: "HTML Table (.html)", category: "Spreadsheet" }
  ],
  json: [
    { value: "json_to_csv", label: "CSV (.csv)", category: "Spreadsheet" }
  ],
  txt: [
    { value: "txt_to_html", label: "HTML (.html)", category: "Document" }
  ],
  html: [
    { value: "html_to_docx", label: "Word Document (.docx)", category: "Document" },
    { value: "html_to_pdf", label: "PDF (.pdf)", category: "Document" },
    { value: "html_to_txt", label: "Plain Text (.txt)", category: "Document" },
    { value: "html_to_md", label: "Markdown (.md)", category: "Document" }
  ],
  md: [
    { value: "md_to_html", label: "HTML (.html)", category: "Document" },
    { value: "md_to_pdf", label: "PDF (.pdf)", category: "Document" },
    { value: "md_to_docx", label: "Word Document (.docx)", category: "Document" }
  ],
  docx: [
    { value: "docx_to_pdf", label: "PDF (.pdf)", category: "Document" },
    { value: "docx_to_html", label: "HTML (.html)", category: "Document" },
    { value: "docx_to_md", label: "Markdown (.md)", category: "Document" },
    { value: "docx_to_txt", label: "Plain Text (.txt)", category: "Document" }
  ],
  pdf: [
    { value: "pdf_to_txt", label: "Plain Text (.txt)", category: "Document" },
    { value: "pdf_to_docx", label: "Word Document (.docx)", category: "Document" },
    { value: "pdf_to_html", label: "HTML Viewer (.html)", category: "Document" },
    { value: "pdf_to_pptx", label: "PowerPoint (.pptx)", category: "Document" },
    { value: "pdf_to_png", label: "ZIP of PNG Images (.zip)", category: "Image" },
    { value: "pdf_to_jpg", label: "ZIP of JPG Images (.zip)", category: "Image" },
    { value: "pdf_to_webp", label: "ZIP of WebP Images (.zip)", category: "Image" }
  ],
  pptx: [
    { value: "pptx_to_pdf", label: "PDF (.pdf)", category: "Presentation" },
    { value: "pptx_to_docx", label: "Word Outline (.docx)", category: "Presentation" },
    { value: "pptx_to_html", label: "Slideshow Viewer (.html)", category: "Presentation" },
    { value: "pptx_to_txt", label: "Plain Text Outline (.txt)", category: "Presentation" }
  ],
  png: [
    { value: "png_to_jpg", label: "JPEG (.jpg)", category: "Image" },
    { value: "png_to_webp", label: "WebP (.webp)", category: "Image" },
    { value: "png_to_bmp", label: "BMP (.bmp)", category: "Image" },
    { value: "png_to_tiff", label: "TIFF (.tiff)", category: "Image" },
    { value: "png_to_gif", label: "GIF (.gif)", category: "Image" },
    { value: "png_to_ico", label: "Icon (.ico)", category: "Image" },
    { value: "png_to_pdf", label: "PDF (.pdf)", category: "Image" },
    { value: "png_to_txt", label: "Extract Text (OCR) (.txt)", category: "Document" }
  ],
  jpg: [
    { value: "jpg_to_png", label: "PNG (.png)", category: "Image" },
    { value: "jpg_to_webp", label: "WebP (.webp)", category: "Image" },
    { value: "jpg_to_bmp", label: "BMP (.bmp)", category: "Image" },
    { value: "jpg_to_tiff", label: "TIFF (.tiff)", category: "Image" },
    { value: "jpg_to_gif", label: "GIF (.gif)", category: "Image" },
    { value: "jpg_to_pdf", label: "PDF (.pdf)", category: "Image" },
    { value: "jpg_to_txt", label: "Extract Text (OCR) (.txt)", category: "Document" }
  ],
  jpeg: [
    { value: "jpeg_to_png", label: "PNG (.png)", category: "Image" },
    { value: "jpeg_to_webp", label: "WebP (.webp)", category: "Image" },
    { value: "jpeg_to_bmp", label: "BMP (.bmp)", category: "Image" },
    { value: "jpeg_to_tiff", label: "TIFF (.tiff)", category: "Image" },
    { value: "jpeg_to_gif", label: "GIF (.gif)", category: "Image" },
    { value: "jpeg_to_pdf", label: "PDF (.pdf)", category: "Image" },
    { value: "jpeg_to_txt", label: "Extract Text (OCR) (.txt)", category: "Document" }
  ],
  webp: [
    { value: "webp_to_png", label: "PNG (.png)", category: "Image" },
    { value: "webp_to_jpg", label: "JPEG (.jpg)", category: "Image" },
    { value: "webp_to_bmp", label: "BMP (.bmp)", category: "Image" },
    { value: "webp_to_tiff", label: "TIFF (.tiff)", category: "Image" },
    { value: "webp_to_gif", label: "GIF (.gif)", category: "Image" },
    { value: "webp_to_pdf", label: "PDF (.pdf)", category: "Image" },
    { value: "webp_to_txt", label: "Extract Text (OCR) (.txt)", category: "Document" }
  ],
  bmp: [
    { value: "bmp_to_png", label: "PNG (.png)", category: "Image" },
    { value: "bmp_to_jpg", label: "JPEG (.jpg)", category: "Image" },
    { value: "bmp_to_webp", label: "WebP (.webp)", category: "Image" },
    { value: "bmp_to_pdf", label: "PDF (.pdf)", category: "Image" },
    { value: "bmp_to_txt", label: "Extract Text (OCR) (.txt)", category: "Document" }
  ],
  tiff: [
    { value: "tiff_to_png", label: "PNG (.png)", category: "Image" },
    { value: "tiff_to_jpg", label: "JPEG (.jpg)", category: "Image" },
    { value: "tiff_to_webp", label: "WebP (.webp)", category: "Image" },
    { value: "tiff_to_pdf", label: "PDF (.pdf)", category: "Image" },
    { value: "tiff_to_txt", label: "Extract Text (OCR) (.txt)", category: "Document" }
  ],
  gif: [
    { value: "gif_to_png", label: "PNG (.png)", category: "Image" },
    { value: "gif_to_jpg", label: "JPEG (.jpg)", category: "Image" },
    { value: "gif_to_webp", label: "WebP (.webp)", category: "Image" },
    { value: "gif_to_pdf", label: "PDF (.pdf)", category: "Image" },
    { value: "gif_to_txt", label: "Extract Text (OCR) (.txt)", category: "Document" }
  ],
  heic: [
    { value: "heic_to_png", label: "PNG (.png)", category: "Image" },
    { value: "heic_to_jpg", label: "JPEG (.jpg)", category: "Image" },
    { value: "heic_to_webp", label: "WebP (.webp)", category: "Image" },
    { value: "heic_to_pdf", label: "PDF (.pdf)", category: "Image" },
    { value: "heic_to_txt", label: "Extract Text (OCR) (.txt)", category: "Document" }
  ]
};

export default function DocumentConverter() {
  const [file, setFile] = useState<File | null>(null);
  const [conversionType, setConversionType] = useState<string>("");
  const [isConverting, setIsConverting] = useState(false);
  const [progress, setProgress] = useState(0);
  const [activeStep, setActiveStep] = useState<string>("Ready");
  const [downloadUrl, setDownloadUrl] = useState<string | null>(null);
  const [downloadFilename, setDownloadFilename] = useState<string | null>(null);
  const [isMounted, setIsMounted] = useState(false);
  const [isDragging, setIsDragging] = useState(false);

  // For the Capabilites Explorer widget in the sidebar
  const [explorerTab, setExplorerTab] = useState<string>("pdf");
  const [searchQuery, setSearchQuery] = useState<string>("");

  useEffect(() => {
    setIsMounted(true);
  }, []);

  const fileExtension = useMemo(() => {
    if (!file) return null;
    return file.name.split('.').pop()?.toLowerCase() || null;
  }, [file]);

  const availableOptions = useMemo(() => {
    if (!fileExtension) return [];
    return CONVERSION_OPTIONS[fileExtension] || [];
  }, [fileExtension]);

  const optionsByCategory = useMemo(() => {
    const categories: Record<string, ConversionOption[]> = {};
    availableOptions.forEach((opt) => {
      if (!categories[opt.category]) {
        categories[opt.category] = [];
      }
      categories[opt.category].push(opt);
    });
    return categories;
  }, [availableOptions]);

  const getFileIcon = (ext: string | null, sizeClass = "w-10 h-10") => {
    if (!ext) return <Upload className={`${sizeClass} text-slate-400 group-hover:text-indigo-400 transition-colors`} />;

    const spreadsheetExts = ["csv", "xlsx", "xls", "json"];
    const imgExts = ["png", "jpg", "jpeg", "webp", "bmp", "tiff", "gif", "heic", "ico"];
    const pptExts = ["pptx", "ppt"];

    if (spreadsheetExts.includes(ext)) {
      return <FileSpreadsheet className={`${sizeClass} text-emerald-400`} />;
    }
    if (imgExts.includes(ext)) {
      return <FileImage className={`${sizeClass} text-pink-400`} />;
    }
    if (pptExts.includes(ext)) {
      return <Presentation className={`${sizeClass} text-amber-400`} />;
    }
    if (ext === "pdf") {
      return <FileText className={`${sizeClass} text-rose-400`} />;
    }
    return <FileText className={`${sizeClass} text-indigo-400`} />;
  };

  const handleFileChange = (e: React.ChangeEvent<HTMLInputElement>) => {
    if (e.target.files && e.target.files.length > 0) {
      const selectedFile = e.target.files[0];
      setFile(selectedFile);
      setDownloadUrl(null);

      const newExt = selectedFile.name.split('.').pop()?.toLowerCase() || "";
      const opts = CONVERSION_OPTIONS[newExt] || [];
      if (opts.length > 0) {
        setConversionType(opts[0].value);
      } else {
        setConversionType("");
      }
    }
  };

  const handleDragOver = (e: React.DragEvent) => {
    e.preventDefault();
    setIsDragging(true);
  };

  const handleDragLeave = () => {
    setIsDragging(false);
  };

  const handleDrop = (e: React.DragEvent) => {
    e.preventDefault();
    setIsDragging(false);

    if (e.dataTransfer.files && e.dataTransfer.files.length > 0) {
      const selectedFile = e.dataTransfer.files[0];
      const ext = selectedFile.name.split('.').pop()?.toLowerCase() || "";
      if (CONVERSION_OPTIONS[ext]) {
        setFile(selectedFile);
        setDownloadUrl(null);
        const opts = CONVERSION_OPTIONS[ext];
        setConversionType(opts[0].value);
      } else {
        toast.error(`Unsupported file type: .${ext}`);
      }
    }
  };

  const handleConvert = async () => {
    if (!file) {
      toast.error("Please select a file first");
      return;
    }

    setIsConverting(true);
    setProgress(5);
    setActiveStep("Initializing conversion pipeline...");
    setDownloadUrl(null);

    const formData = new FormData();
    formData.append("file", file);
    formData.append("conversionType", conversionType);

    try {
      const interval = setInterval(() => {
        setProgress((prev) => {
          if (prev < 30) {
            setActiveStep("Uploading and parsing input file...");
            return prev + 5;
          }
          if (prev < 70) {
            setActiveStep("Running server-side transformation algorithms...");
            return prev + 8;
          }
          if (prev < 95) {
            setActiveStep("Synthesizing, rendering layout, and packaging...");
            return prev + 3;
          }
          return prev;
        });
      }, 400);

      const response = await fetch("/api/convert", {
        method: "POST",
        body: formData,
      });

      clearInterval(interval);

      if (!response.ok) {
        const errData = await response.json().catch(() => null);
        throw new Error(errData?.details || errData?.error || "Conversion engine failed.");
      }

      setProgress(100);
      setActiveStep("Output synthesis complete!");

      const blob = await response.blob();
      const url = window.URL.createObjectURL(blob);

      const disposition = response.headers.get("content-disposition");
      let filename = "converted_file";
      if (disposition && disposition.indexOf("filename=") !== -1) {
        const matches = /filename="([^"]+)"/.exec(disposition);
        if (matches != null && matches[1]) {
          filename = matches[1];
        }
      }

      setDownloadUrl(url);
      setDownloadFilename(filename);
      toast.success("Document synthesized successfully!");

    } catch (error: any) {
      console.error(error);
      toast.error(error.message || "An unexpected system error occurred");
      setProgress(0);
      setActiveStep("Failure");
    } finally {
      setIsConverting(false);
    }
  };

  const handleDownload = () => {
    if (!downloadUrl) return;
    const a = document.createElement('a');
    a.href = downloadUrl;
    a.download = downloadFilename || "converted_file";
    document.body.appendChild(a);
    a.click();
    document.body.removeChild(a);
    toast.success("Download started!");
  };

  const fileAcceptString = Object.keys(CONVERSION_OPTIONS)
    .map((ext) => `.${ext}`)
    .join(",");

  // Helper for Capabilites explorer
  const explorerOptions = useMemo(() => {
    const opts = CONVERSION_OPTIONS[explorerTab] || [];
    if (!searchQuery) return opts;
    return opts.filter(o => o.label.toLowerCase().includes(searchQuery.toLowerCase()));
  }, [explorerTab, searchQuery]);

  return (
    <main className="relative min-h-screen bg-[#070b14] text-slate-100 overflow-x-hidden flex flex-col items-center p-4 md:p-8 lg:p-12 font-sans">
      
      {/* Decorative premium animated background orbs */}
      <div className="absolute top-[-10%] left-[-10%] w-[50vw] h-[50vw] bg-indigo-600/10 rounded-full blur-[160px] animate-pulse pointer-events-none" />
      <div className="absolute bottom-[-10%] right-[-10%] w-[50vw] h-[50vw] bg-purple-600/10 rounded-full blur-[180px] animate-pulse [animation-delay:3s] pointer-events-none" />
      
      {/* Premium abstract background grid pattern */}
      <div className="absolute inset-0 bg-[linear-gradient(to_right,#ffffff03_1px,transparent_1px),linear-gradient(to_bottom,#ffffff03_1px,transparent_1px)] bg-[size:3.5rem_3.5rem] [mask-image:radial-gradient(ellipse_60%_50%_at_50%_50%,#000_80%,transparent_100%)] pointer-events-none" />

      {/* Modern, top navigation brand layout */}
      <header className="relative w-full max-w-6xl flex flex-col sm:flex-row items-center justify-between gap-4 border-b border-white/5 pb-6 mb-10 z-10">
        <div className="flex items-center gap-3">
          <div className="p-2 bg-gradient-to-tr from-indigo-500 to-purple-600 rounded-xl shadow-[0_0_20px_rgba(99,102,241,0.3)]">
            <FolderSync className="w-6 h-6 text-white" />
          </div>
          <div>
            <h1 className="text-xl font-bold tracking-tight bg-clip-text text-transparent bg-gradient-to-r from-white via-indigo-100 to-indigo-300">
              OmniConvert
            </h1>
            <p className="text-[10px] sm:text-xs text-slate-500 font-medium">
              Enterprise Document Synthesis Engine
            </p>
          </div>
        </div>

        <div className="flex items-center gap-3">
          {/* Active backend status indicator */}
          <div className="flex items-center gap-2 bg-[#0d1527] border border-emerald-500/20 px-3 py-1.5 rounded-full shadow-[0_0_15px_rgba(16,185,129,0.05)]">
            <span className="relative flex h-2 w-2">
              <span className="animate-ping absolute inline-flex h-full w-full rounded-full bg-emerald-400 opacity-75"></span>
              <span className="relative inline-flex rounded-full h-2 w-2 bg-emerald-500"></span>
            </span>
            <span className="text-[10px] sm:text-xs font-semibold text-emerald-400 tracking-wide">
              PYTHON SANDBOX: ACTIVE
            </span>
          </div>

          <div className="hidden md:flex items-center gap-1.5 bg-[#0f172a]/80 border border-white/5 px-3 py-1.5 rounded-full text-[11px] font-mono text-slate-400">
            <ShieldCheck className="w-3.5 h-3.5 text-indigo-400" /> Secure Execution
          </div>
        </div>
      </header>

      {/* Main Workspace Layout */}
      <div className="relative w-full max-w-6xl grid grid-cols-1 lg:grid-cols-12 gap-8 items-start z-10">

        {/* LEFT COLUMN: The Conversion Workspace (Col 7) */}
        <section className="lg:col-span-7 space-y-6">
          <Card className="border border-white/10 shadow-[0_0_50px_rgba(0,0,0,0.3)] bg-[#0c1222]/80 backdrop-blur-2xl transition-all duration-300 overflow-hidden">
            
            {/* Elegant Header with State Indicators */}
            <CardHeader className="space-y-1.5 border-b border-white/5 pb-5">
              <div className="flex items-center justify-between">
                <CardTitle className="text-lg font-bold text-slate-100 flex items-center gap-2.5">
                  <Cpu className="w-4 h-4 text-indigo-400" />
                  {downloadUrl ? "Synthesis Successful" : "Conversion Workspace"}
                </CardTitle>
                {downloadUrl && (
                  <span className="text-[10px] sm:text-xs text-emerald-400 bg-emerald-500/10 border border-emerald-500/20 px-2 py-0.5 rounded font-mono font-bold tracking-wide uppercase">
                    Done
                  </span>
                )}
              </div>
              <CardDescription className="text-slate-400 text-xs leading-relaxed">
                {downloadUrl 
                  ? "Your document layout was successfully compiled. Download the output file below." 
                  : "Upload a file and choose your desired format to trigger high-fidelity server-side compilation."
                }
              </CardDescription>
            </CardHeader>

            <CardContent className="space-y-6 pt-6">

              {/* Upload Zone & File State */}
              {downloadUrl ? (
                /* Completed File Preview Card */
                <div className="bg-[#111827]/40 border border-indigo-500/20 rounded-xl p-4 flex items-center justify-between shadow-[inset_0_0_20px_rgba(99,102,241,0.02)] animate-fadeIn">
                  <div className="flex items-center space-x-3.5 min-w-0">
                    <div className="p-3 bg-emerald-500/10 border border-emerald-500/20 rounded-xl text-emerald-400">
                      {getFileIcon(fileExtension, "w-8 h-8")}
                    </div>
                    <div className="min-w-0">
                      <span className="text-xs sm:text-sm font-bold text-slate-200 block truncate max-w-[200px] sm:max-w-[300px]">
                        {file ? file.name : "document"}
                      </span>
                      <span className="text-[10px] sm:text-xs text-slate-400 block font-mono mt-0.5">
                        {file ? `${(file.size / 1024).toFixed(2)} KB` : ""} • <span className="text-emerald-400 font-semibold font-sans">Layout Preserved</span>
                      </span>
                    </div>
                  </div>
                  <div className="flex items-center gap-2 shrink-0">
                    <span className="text-[10px] font-mono font-bold text-slate-500 uppercase px-2 py-0.5 bg-slate-900 rounded border border-white/5 hidden sm:inline-block">
                      {fileExtension}
                    </span>
                    <div className="p-1.5 bg-emerald-500/10 rounded-full border border-emerald-500/20 text-emerald-400">
                      <CheckCircle2 className="w-4 h-4" />
                    </div>
                  </div>
                </div>
              ) : file ? (
                /* Selected File Detail Card with Clear Button */
                <div className="bg-[#111827]/50 border border-indigo-500/20 rounded-xl p-4 flex items-center justify-between shadow-[inset_0_0_25px_rgba(99,102,241,0.03)] animate-fadeIn">
                  <div className="flex items-center space-x-3.5 min-w-0">
                    <div className="p-3 bg-indigo-500/10 border border-indigo-500/20 rounded-xl">
                      {getFileIcon(fileExtension, "w-8 h-8")}
                    </div>
                    <div className="min-w-0">
                      <span className="text-xs sm:text-sm font-bold text-slate-200 block truncate max-w-[200px] sm:max-w-[280px]">
                        {file.name}
                      </span>
                      <span className="text-[10px] sm:text-xs text-slate-400 block font-mono mt-0.5">
                        {(file.size / 1024).toFixed(2)} KB • <span className="text-indigo-400 font-semibold font-sans">Ready for compile</span>
                      </span>
                    </div>
                  </div>
                  <Button 
                    variant="ghost" 
                    size="icon" 
                    className="h-8 w-8 rounded-lg text-slate-400 hover:text-rose-400 hover:bg-rose-500/10 transition-colors"
                    onClick={() => {
                      setFile(null);
                      setDownloadUrl(null);
                      setProgress(0);
                      setConversionType("");
                    }}
                  >
                    <X className="w-4 h-4" />
                  </Button>
                </div>
              ) : (
                /* Primary Interactive Drag-and-Drop Area */
                <div className="space-y-2">
                  <div className="flex justify-between items-center px-1">
                    <Label htmlFor="file-upload" className="text-slate-300 text-xs font-semibold uppercase tracking-wider">Source Document</Label>
                    <span className="text-[10px] font-semibold text-indigo-400">Secure Sandboxing</span>
                  </div>

                  <div
                    className={`relative group rounded-xl overflow-hidden cursor-pointer transition-all duration-300 ${isDragging
                      ? "border-2 border-dashed border-indigo-500 bg-indigo-950/20 shadow-[inset_0_0_30px_rgba(99,102,241,0.15)]"
                      : "border border-white/10 bg-slate-950/20 hover:border-indigo-500/30 hover:bg-[#0f172a]/30"
                    }`}
                    onDragOver={handleDragOver}
                    onDragLeave={handleDragLeave}
                    onDrop={handleDrop}
                  >
                    <Input
                      id="file-upload"
                      type="file"
                      onChange={handleFileChange}
                      className="pt-6 pb-6 cursor-pointer opacity-0 absolute inset-0 z-20"
                      accept={fileAcceptString}
                    />

                    <div className="flex flex-col items-center justify-center p-8 space-y-4 text-center z-10 pointer-events-none">
                      <div className="p-3.5 bg-slate-900/80 rounded-xl border border-white/5 shadow-lg group-hover:scale-105 transition-transform duration-300">
                        <Upload className="w-8 h-8 text-indigo-400 animate-pulse" />
                      </div>

                      <div className="space-y-1 max-w-sm">
                        <span className="text-sm font-bold text-slate-200 group-hover:text-indigo-300 transition-colors block">
                          Drag and drop file here, or click to browse
                        </span>
                        <span className="text-[11px] text-slate-400 block leading-normal pt-1 px-4">
                          PDF, Word, PPTX, HEIC, PNG, Excel, Markdown, CSV, and standard image layers are fully supported.
                        </span>
                      </div>
                    </div>
                  </div>
                </div>
              )}

              {/* Categorized Format Selection */}
              {file && (
                <div className={`animate-fadeIn transition-all duration-300 ${downloadUrl ? "bg-slate-900/30 p-3 rounded-lg border border-white/5 flex items-center justify-between gap-4" : "space-y-2"}`}>
                  <Label className={`text-slate-300 font-semibold uppercase tracking-wider ${downloadUrl ? "text-[10px] shrink-0" : "text-xs px-1"}`}>
                    {downloadUrl ? "Compiled Format" : "Target Output Format"}
                  </Label>
                  
                  <div className={downloadUrl ? "w-[180px] sm:w-[220px]" : "w-full"}>
                    <Select
                      value={conversionType}
                      onValueChange={(val) => setConversionType(val || "")}
                      disabled={isMounted ? (!file || availableOptions.length === 0) : false}
                    >
                      <SelectTrigger className={`w-full bg-[#0c1222]/80 border border-white/10 text-slate-200 focus:ring-2 focus:ring-indigo-500 rounded-lg transition-all duration-300 ${downloadUrl ? "h-9 text-xs" : "h-11 text-sm"}`}>
                        <SelectValue placeholder="Select output format">
                          {(val) => {
                            if (!val) return null;
                            const parts = String(val).split("_to_");
                            if (parts.length === 2) {
                              return (
                                <div className="flex items-center gap-2 text-slate-200">
                                  <span className="font-bold text-slate-400 uppercase text-[9px] bg-slate-800 px-2 py-0.5 rounded font-mono">
                                    {parts[0]}
                                  </span>
                                  <ArrowRight className="w-3 h-3 text-slate-500 shrink-0" />
                                  <span className="font-bold text-indigo-400 uppercase text-[9px] bg-indigo-500/10 px-2 py-0.5 rounded border border-indigo-500/20 font-mono">
                                    {parts[1]}
                                  </span>
                                </div>
                              );
                            }
                            return <span className="uppercase text-xs font-semibold">{String(val)}</span>;
                          }}
                        </SelectValue>
                      </SelectTrigger>
                      <SelectContent className="bg-[#090d16] border border-white/10 text-slate-200 rounded-lg shadow-2xl">
                        {Object.entries(optionsByCategory).map(([category, opts]) => (
                          <SelectGroup key={category}>
                            <SelectLabel className="text-[9px] tracking-wider uppercase text-indigo-400 font-bold bg-indigo-500/5 px-2.5 py-1 rounded my-1 border-y border-indigo-500/5">
                              {category}
                            </SelectLabel>
                            {opts.map((opt) => (
                              <SelectItem key={opt.value} value={opt.value} className="hover:bg-indigo-600/20 py-2 cursor-pointer text-xs">
                                <div className="flex items-center space-x-2">
                                  <span className="font-semibold text-slate-400 uppercase text-[9px] bg-slate-800 px-1 py-0.5 rounded font-mono">
                                    {fileExtension}
                                  </span>
                                  <ArrowRight className="w-2.5 h-2.5 text-slate-500" />
                                  <span className="font-medium text-slate-200">{opt.label}</span>
                                </div>
                              </SelectItem>
                            ))}
                          </SelectGroup>
                        ))}
                      </SelectContent>
                    </Select>
                  </div>
                </div>
              )}

              {/* Advanced Conversion Progress */}
              {isConverting && (
                <div className="space-y-3 bg-[#080d1a] border border-white/5 p-4 rounded-xl shadow-[inset_0_0_15px_rgba(99,102,241,0.02)] animate-fadeIn">
                  <div className="flex justify-between items-center text-xs">
                    <span className="text-indigo-400 font-semibold flex items-center gap-2">
                      <Loader2 className="w-3.5 h-3.5 animate-spin" />
                      {activeStep}
                    </span>
                    <span className="text-slate-400 font-mono font-bold">{progress}%</span>
                  </div>
                  <Progress
                    value={progress}
                    className="h-1.5 bg-slate-950 border border-white/5 rounded-full overflow-hidden"
                  />
                </div>
              )}

            </CardContent>

            <CardFooter className={`flex flex-col border-t border-white/5 bg-[#0a0f1c]/80 transition-all duration-300 ${downloadUrl ? "space-y-2 py-4" : "space-y-3 py-5"}`}>
              {!downloadUrl ? (
                <Button
                  className="w-full h-12 text-sm font-bold bg-gradient-to-r from-indigo-500 via-indigo-600 to-purple-600 hover:from-indigo-600 hover:to-purple-700 text-white rounded-lg shadow-lg hover:shadow-indigo-500/20 transition-all duration-300 hover:scale-[1.01] active:scale-[0.99] disabled:opacity-50 disabled:pointer-events-none"
                  onClick={handleConvert}
                  disabled={isMounted ? (!file || isConverting || !conversionType) : false}
                >
                  {isConverting ? (
                    <>
                      <Loader2 className="w-4.5 h-4.5 mr-2 animate-spin text-white" />
                      Compiling in Sandbox...
                    </>
                  ) : (
                    <>
                      Execute Conversion
                      <Sparkles className="w-4 h-4 ml-2 text-indigo-200 animate-pulse" />
                    </>
                  )}
                </Button>
              ) : (
                <div className="grid grid-cols-2 gap-4 w-full animate-fadeIn">
                  <Button
                    variant="default"
                    className="h-11 text-xs sm:text-sm font-bold bg-emerald-500 hover:bg-emerald-600 text-white rounded-lg shadow-lg hover:shadow-emerald-500/20 transition-all duration-300 hover:scale-[1.01] active:scale-[0.99]"
                    onClick={handleDownload}
                  >
                    <FileDown className="w-4 h-4 mr-2" />
                    Download File
                  </Button>
                  <Button
                    variant="outline"
                    className="h-11 text-xs sm:text-sm font-bold border-indigo-500/30 bg-indigo-500/10 hover:bg-indigo-500/20 hover:text-indigo-200 text-indigo-300 rounded-lg shadow-md transition-all duration-300 hover:scale-[1.01] active:scale-[0.99]"
                    onClick={handleConvert}
                    disabled={isConverting}
                  >
                    <RefreshCw className="w-3.5 h-3.5 mr-2" />
                    Re-convert
                  </Button>
                </div>
              )}

              {downloadUrl && (
                <button
                  className="text-xs text-slate-500 hover:text-indigo-400 hover:underline transition-colors mt-2 text-center w-full block py-1 font-semibold"
                  onClick={() => {
                    setFile(null);
                    setDownloadUrl(null);
                    setProgress(0);
                    setDownloadFilename(null);
                    setConversionType("");
                    setActiveStep("Ready");
                  }}
                >
                  Convert Another Document
                </button>
              )}
            </CardFooter>
          </Card>
        </section>

        {/* RIGHT COLUMN: Capabilities & explorer (Col 5) */}
        <aside className="lg:col-span-5 space-y-6">

          {/* Secure Engine Info Widget */}
          <Card className="border border-white/5 bg-[#0a0f1c]/50 backdrop-blur-xl">
            <CardContent className="p-5 space-y-4">
              <div className="flex items-center gap-3">
                <div className="p-2 bg-indigo-500/10 border border-indigo-500/20 rounded-lg text-indigo-400">
                  <ShieldCheck className="w-5 h-5" />
                </div>
                <div>
                  <h3 className="text-sm font-bold text-slate-200">Sandbox Isolation</h3>
                  <p className="text-[10px] text-slate-500 font-medium">100% Secure Local Execution</p>
                </div>
              </div>
              <p className="text-xs text-slate-400 leading-normal">
                Files are loaded, processed, and destroyed inside a secure python runtime. Visual structures, fonts, layouts, and tables are carefully preserved using advanced rendering fallbacks.
              </p>
            </CardContent>
          </Card>

          {/* Capabilities Explorer Widget */}
          <Card className="border border-white/5 bg-[#0a0f1c]/40 backdrop-blur-xl">
            <CardHeader className="p-5 pb-3 space-y-1.5">
              <CardTitle className="text-sm font-bold text-slate-200 flex items-center gap-2">
                <Compass className="w-4 h-4 text-indigo-400" />
                Capabilities Explorer
              </CardTitle>
              <CardDescription className="text-[11px] text-slate-500">
                Explore supported conversion paths built in our Python engine.
              </CardDescription>
            </CardHeader>
            <CardContent className="p-5 pt-0 space-y-4">
              
              {/* Category selector row */}
              <div className="grid grid-cols-4 gap-1 p-1 bg-slate-950/60 rounded-lg border border-white/5">
                {[
                  { id: "pdf", label: "PDF" },
                  { id: "docx", label: "Word" },
                  { id: "pptx", label: "Slides" },
                  { id: "png", label: "Image" }
                ].map((tab) => (
                  <button
                    key={tab.id}
                    className={`py-1.5 text-[10px] font-bold rounded transition-colors ${explorerTab === tab.id
                      ? "bg-indigo-600 text-white shadow-sm"
                      : "text-slate-400 hover:text-slate-200"
                    }`}
                    onClick={() => {
                      setExplorerTab(tab.id);
                      setSearchQuery("");
                    }}
                  >
                    {tab.label}
                  </button>
                ))}
              </div>

              {/* Sub-search within explorer */}
              <div className="relative">
                <Search className="absolute left-2.5 top-2.5 w-3.5 h-3.5 text-slate-600" />
                <Input
                  type="text"
                  placeholder="Filter targets (e.g. excel, html)..."
                  value={searchQuery}
                  onChange={(e) => setSearchQuery(e.target.value)}
                  className="pl-8 bg-slate-950/40 border-white/5 h-8.5 text-xs text-slate-300 placeholder:text-slate-600 focus:ring-indigo-500 rounded-lg"
                />
              </div>

              {/* Explorer List */}
              <div className="space-y-1 max-h-[170px] overflow-y-auto pr-1 scrollbar-thin">
                {explorerOptions.length > 0 ? (
                  explorerOptions.map((opt) => (
                    <div
                      key={opt.value}
                      className="group flex items-center justify-between p-2 rounded-lg bg-slate-900/25 border border-white/2 hover:border-indigo-500/10 hover:bg-[#0c1222]/30 transition-colors text-[11px]"
                    >
                      <div className="flex items-center space-x-2">
                        <span className="font-bold text-slate-400 uppercase text-[9px] bg-slate-950 px-1 py-0.5 rounded font-mono">
                          {explorerTab}
                        </span>
                        <ArrowRight className="w-2.5 h-2.5 text-slate-600" />
                        <span className="font-semibold text-slate-300">{opt.label}</span>
                      </div>
                      <ArrowUpRight className="w-3 h-3 text-slate-600 group-hover:text-indigo-400 transition-colors" />
                    </div>
                  ))
                ) : (
                  <p className="text-[11px] text-slate-600 text-center py-4 italic">No matching targets found</p>
                )}
              </div>
            </CardContent>
          </Card>

        </aside>
      </div>

      {/* Styled Footer */}
      <footer className="relative w-full max-w-6xl text-center border-t border-white/5 mt-16 pt-6 pb-2 text-[10px] text-slate-600 z-10">
        <p className="font-medium tracking-wide">
          OmniConvert Engine • Sandboxed Python Execution Layer • Powered by playwright + easyocr + PyMuPDF
        </p>
      </footer>
    </main>
  );
}
