/**
 * @license
 * SPDX-License-Identifier: Apache-2.0
 */

import React, { useState, useEffect, useMemo, useRef } from 'react';
import { 
  Activity, 
  ShieldAlert, 
  Users, 
  Layers, 
  Clock, 
  ExternalLink, 
  CheckCircle2, 
  XCircle, 
  Filter,
  RefreshCw,
  Zap,
  Cpu,
  Database,
  Search,
  Terminal,
  Download,
  Info,
  ChevronRight,
  X,
  Radio,
  Globe,
  Lock,
  Eye,
  AlertTriangle,
  Menu,
  Bell,
  Settings,
  Camera,
  Maximize2,
  Video,
  Grid,
  MapPin,
  Check,
  ZapOff
} from 'lucide-react';
import { 
  XAxis, 
  YAxis, 
  CartesianGrid, 
  Tooltip, 
  ResponsiveContainer, 
  PieChart, 
  Pie, 
  Cell,
  AreaChart,
  Area
} from 'recharts';
import { motion, AnimatePresence } from 'motion/react';
import { Toaster, toast } from 'sonner';
import { clsx, type ClassValue } from 'clsx';
import { twMerge } from 'tailwind-merge';
import { DashboardData, ApiEvent } from './types';

// Utility for tailwind classes
function cn(...inputs: ClassValue[]) {
  return twMerge(clsx(inputs));
}

const COLORS = ['#10B981', '#3B82F6', '#8B5CF6', '#F59E0B'];

interface CameraLocation {
  id: string;
  name: string;
  zone: string;
  type: string;
  res: string;
  angle: string;
  x: number; // percentage on map
  y: number; // percentage on map
  fovAngle: number; // SVG cone rotation deg
  status: 'active' | 'warning' | 'offline';
  floor: number;
  ip: string;
}

const CAMERAS_DATA: CameraLocation[] = [
  { id: 'CAM-01', name: 'Камера 01 (Главный вход / Тамбур)', zone: 'Входная группа (Ось 1-2 / В)', type: 'Купольная 4 Мп IR 30m WDR', res: '2560x1440 25fps', angle: '90° (Обзор входа)', x: 12, y: 35, fovAngle: 135, status: 'active', floor: 1, ip: '192.168.10.101' },
  { id: 'CAM-02', name: 'Камера 02 (Лестничная клетка ЛК-1)', zone: 'Лестница 1 (Ось 3-4 / В)', type: 'Купольная 4 Мп IR 30m WDR', res: '2560x1440 25fps', angle: '85° (Лестничный пролет)', x: 26, y: 25, fovAngle: 180, status: 'active', floor: 1, ip: '192.168.10.102' },
  { id: 'CAM-03', name: 'Камера 03 (Коридор Западный 1-5)', zone: 'Главный коридор (Ось 4-6 / Б-В)', type: 'Цилиндрическая 4 Мп WDR', res: '2560x1440 25fps', angle: '80° (Вдоль коридора)', x: 38, y: 55, fovAngle: 0, status: 'active', floor: 1, ip: '192.168.10.103' },
  { id: 'CAM-04', name: 'Камера 04 (Центральный Холл / Т-перекресток)', zone: 'Центральный холл (Ось 7-8 / Б)', type: 'Панорамная 4К 360° / FishEye', res: '3840x2160 25fps', angle: '120° Wide Angle', x: 55, y: 58, fovAngle: 90, status: 'active', floor: 1, ip: '192.168.10.104' },
  { id: 'CAM-05', name: 'Камера 05 (Коридор Восточный 8-12)', zone: 'Восточное крыло (Ось 9-11 / Б-В)', type: 'Цилиндрическая 4 Мп WDR', res: '2560x1440 25fps', angle: '80° (Вдоль коридора)', x: 74, y: 58, fovAngle: 180, status: 'active', floor: 1, ip: '192.168.10.105' },
  { id: 'CAM-06', name: 'Камера 06 (Запасный выход / Лестница ЛК-2)', zone: 'Выход ЛК-2 (Ось 12-13 / А-Б)', type: 'Купольная антивандальная IK10', res: '2560x1440 25fps', angle: '90° (Дверь выходя/лестница)', x: 91, y: 72, fovAngle: 225, status: 'active', floor: 1, ip: '192.168.10.106' },
];

export default function App() {
  const [dashboard, setDashboard] = useState<DashboardData | null>(null);
  const [events, setEvents] = useState<ApiEvent[]>([]);
  const [filter, setFilter] = useState<string>('all');
  const [search, setSearch] = useState<string>('');
  const [isConnected, setIsConnected] = useState(false);
  const [selectedEvent, setSelectedEvent] = useState<ApiEvent | null>(null);
  const [logs, setLogs] = useState<string[]>([]);
  const [activeTab, setActiveTab] = useState('cctv');
  const [selectedFloor, setSelectedFloor] = useState<number>(1);
  const [selectedCam, setSelectedCam] = useState<CameraLocation | null>(CAMERAS_DATA[0]);
  const [showFov, setShowFov] = useState(true);
  const [isRefreshing, setIsRefreshing] = useState(false);
  const logContainerRef = useRef<HTMLDivElement>(null);

  const [isMobile, setIsMobile] = useState(false);

  useEffect(() => {
    const checkMobile = () => setIsMobile(window.innerWidth < 768);
    checkMobile();
    window.addEventListener('resize', checkMobile);
    return () => window.removeEventListener('resize', checkMobile);
  }, []);

  const fetchDashboard = async () => {
    setIsRefreshing(true);
    try {
      const res = await fetch('/api/dashboard');
      const data = await res.json();
      setDashboard(data);
    } catch (err) {
      console.error("Failed to fetch dashboard", err);
    } finally {
      setIsRefreshing(false);
    }
  };

  useEffect(() => {
    fetchDashboard();
    const interval = setInterval(fetchDashboard, 5000);
    return () => clearInterval(interval);
  }, []);

  useEffect(() => {
    const fetchEvents = async () => {
      try {
        const res = await fetch('/api/events?limit=50');
        const data = await res.json();
        setEvents(data);
      } catch (err) {
        console.error("Failed to fetch events", err);
      }
    };
    fetchEvents();
  }, []);

  useEffect(() => {
    const protocol = window.location.protocol === 'https:' ? 'wss:' : 'ws:';
    const ws = new WebSocket(`${protocol}//${window.location.host}/ws`);

    ws.onopen = () => {
      setIsConnected(true);
      addLog("СИСТЕМА СОТ: Связь с сервером видеоаналитики установлена.");
    };
    ws.onclose = () => {
      setIsConnected(false);
    };
    ws.onmessage = (event) => {
      const newEvent = JSON.parse(event.data);
      setEvents(prev => [newEvent, ...prev]);
    };

    return () => ws.close();
  }, []);

  const addLog = (msg: string) => {
    const timestamp = new Date().toLocaleTimeString();
    setLogs(prev => [...prev.slice(-49), `[${timestamp}] ${msg}`]);
  };

  const filteredEvents = useMemo(() => {
    return events.filter(e => {
      const matchesFilter = filter === 'all' || 
                           (filter === 'joins' && e.type === 'tg_join') || 
                           (filter === 'leaks' && e.type === 'secret_leak');
      const matchesSearch = e.title.toLowerCase().includes(search.toLowerCase()) || 
                           e.repo.toLowerCase().includes(search.toLowerCase());
      return matchesFilter && matchesSearch;
    });
  }, [events, filter, search]);

  const timelineData = useMemo(() => {
    if (!dashboard) return [];
    return dashboard.events_timeline.labels.map((label, i) => ({
      name: label,
      value: dashboard.events_timeline.data[i]
    }));
  }, [dashboard]);

  const pieData = useMemo(() => {
    if (!dashboard) return [];
    return dashboard.sources_distribution.labels.map((label, i) => ({
      name: label,
      value: dashboard.sources_distribution.data[i]
    }));
  }, [dashboard]);

  return (
    <div className="min-h-screen bg bg-[#090D14] text-white selection:bg-accent selection:text-black pb-10 font-sans">
      <Toaster theme="dark" position="top-right" richColors />
      <div className="fixed inset-0 subtle-grid pointer-events-none opacity-20" />

      {/* Navigation Header */}
      <nav className="sticky top-0 z-50 bg-[#0B101B]/90 backdrop-blur-md border-b border-white/10">
        <div className="max-w-[1600px] mx-auto px-4 md:px-6 h-16 flex items-center justify-between">
          <div className="flex items-center gap-4 md:gap-8">
            <div className="flex items-center gap-3">
              <div className="w-9 h-9 bg-accent rounded-lg flex items-center justify-center shadow-lg shadow-accent/20">
                <Camera className="text-black" size={20} />
              </div>
              <div className="flex flex-col">
                <span className="font-bold tracking-tight text-base md:text-lg flex items-center gap-2">
                  СОТ <span className="text-accent text-xs font-mono bg-accent/10 px-2 py-0.5 rounded border border-accent/20">РД ППТ/26-15</span>
                </span>
                <span className="text-[10px] text-muted tracking-wider">СИСТЕМА ВИДЕОНАБЛЮДЕНИЯ И БЕЗОПАСНОСТИ</span>
              </div>
            </div>
            <div className="hidden lg:flex items-center gap-1">
              <NavButton active={activeTab === 'cctv'} onClick={() => setActiveTab('cctv')}>
                <Video size={15} className="mr-1.5 inline" /> Схема и Камеры (СОТ)
              </NavButton>
              <NavButton active={activeTab === 'dashboard'} onClick={() => setActiveTab('dashboard')}>
                <Activity size={15} className="mr-1.5 inline" /> Мониторинг
              </NavButton>
            </div>
          </div>
          <div className="flex items-center gap-2 md:gap-4">
            <div className="flex items-center gap-2 px-3 py-1.5 bg-accent/10 rounded-full border border-accent/30">
              <div className={cn("w-2 h-2 rounded-full", isConnected ? "bg-accent animate-pulse" : "bg-red-500")} />
              <span className="text-[10px] uppercase tracking-wider font-bold text-accent">
                {isConnected ? 'СОТ: Активна (6 Камер)' : 'Связь потеряна'}
              </span>
            </div>
          </div>
        </div>
      </nav>

      <main className="relative z-10 max-w-[1600px] mx-auto px-4 md:px-6 py-6 space-y-6">
        {/* Navigation Tabs Mobile */}
        <div className="flex lg:hidden bg-white/5 p-1 rounded-xl border border-white/10 gap-1">
          <button
            onClick={() => setActiveTab('cctv')}
            className={cn("flex-1 py-2 text-xs font-bold rounded-lg flex items-center justify-center gap-1.5", activeTab === 'cctv' ? "bg-accent text-black" : "text-muted")}
          >
            <Video size={14} /> Схема Камер
          </button>
          <button
            onClick={() => setActiveTab('dashboard')}
            className={cn("flex-1 py-2 text-xs font-bold rounded-lg flex items-center justify-center gap-1.5", activeTab === 'dashboard' ? "bg-accent text-black" : "text-muted")}
          >
            <Activity size={14} /> Мониторинг
          </button>
        </div>

        {activeTab === 'cctv' && (
          <div className="space-y-6">
            {/* Top Control Bar */}
            <div className="flex flex-col md:flex-row justify-between items-start md:items-center gap-4 bg-white/[0.02] border border-white/10 p-4 rounded-2xl backdrop-blur-md">
              <div className="space-y-1">
                <h1 className="text-xl md:text-2xl font-bold tracking-tight flex items-center gap-2">
                  <MapPin className="text-accent" size={22} /> План расстановки видеокамер (1-3 этажи)
                </h1>
                <p className="text-muted text-xs">Раздел СПС.СОУЭ.СКУД.АУПП.ПЗ — План здания в осях 1-13 / А-В (Купольные и Цилиндрические IP-камеры)</p>
              </div>

              <div className="flex flex-wrap items-center gap-3">
                {/* Floor Switcher */}
                <div className="flex items-center bg-black/60 p-1 rounded-xl border border-white/10">
                  <span className="text-[10px] font-bold text-muted uppercase tracking-wider px-2">Этаж:</span>
                  {[1, 2, 3].map(fl => (
                    <button
                      key={fl}
                      onClick={() => {
                        setSelectedFloor(fl);
                        toast.info(`Переключение на ${fl} этаж (Схема аналогична по осям 1-13)`);
                      }}
                      className={cn(
                        "px-3 py-1.5 text-xs font-bold rounded-lg transition-all",
                        selectedFloor === fl ? "bg-accent text-black shadow-md shadow-accent/20" : "text-muted hover:text-white"
                      )}
                    >
                      {fl} этаж
                    </button>
                  ))}
                </div>

                {/* FOV Toggle */}
                <button
                  onClick={() => setShowFov(!showFov)}
                  className={cn(
                    "px-3 py-2 text-xs font-bold rounded-xl border transition-all flex items-center gap-2",
                    showFov ? "bg-accent/10 border-accent/40 text-accent" : "bg-white/5 border-white/10 text-muted"
                  )}
                >
                  <Eye size={14} /> {showFov ? "Углы обзора (FOV): ВКЛ" : "Углы обзора: ВЫКЛ"}
                </button>
              </div>
            </div>

            {/* Main Interactive Scheme & Camera Details */}
            <div className="grid grid-cols-1 xl:grid-cols-3 gap-6">
              {/* Architectural Blueprint Visualizer */}
              <div className="xl:col-span-2 glass-card p-4 md:p-6 space-y-4 flex flex-col justify-between relative overflow-hidden">
                <div className="flex items-center justify-between border-b border-white/10 pb-3">
                  <div className="flex items-center gap-3">
                    <span className="w-2.5 h-2.5 rounded-full bg-accent animate-ping" />
                    <span className="text-xs font-bold uppercase tracking-widest text-accent">
                      ПЛАН ЗДАНИЯ ({selectedFloor} ЭТАЖ) — ОСИ 1 - 13
                    </span>
                  </div>
                  <span className="text-[10px] font-mono text-muted">Масштаб 1:100 | Проект РД ППТ/26-15</span>
                </div>

                {/* SVG Floor Blueprint Area */}
                <div className="relative w-full aspect-[16/8] md:aspect-[16/7] bg-[#070B12] border border-accent/20 rounded-xl p-2 md:p-4 overflow-hidden group select-none shadow-2xl">
                  {/* Grid overlay */}
                  <div className="absolute inset-0 bg-[radial-gradient(#10B981_1px,transparent_1px)] [background-size:16px_16px] opacity-10 pointer-events-none" />

                  {/* SVG Building Structure */}
                  <svg className="w-full h-full" viewBox="0 0 1000 450" fill="none" xmlns="http://www.w3.org/2000/svg">
                    {/* Outer Building Walls */}
                    <rect x="50" y="60" width="900" height="330" rx="4" stroke="#3B82F6" strokeWidth="4" fill="#0B132B" fillOpacity="0.7" />

                    {/* Inner Corridors & Rooms */}
                    {/* Horizontal Main Corridor */}
                    <line x1="50" y1="210" x2="950" y2="210" stroke="#1E293B" strokeWidth="6" />
                    <line x1="50" y1="270" x2="950" y2="270" stroke="#1E293B" strokeWidth="6" />

                    {/* Staircases ЛК-1 and ЛК-2 */}
                    {/* ЛК-1 near Axis 3 */}
                    <rect x="220" y="75" width="90" height="120" stroke="#F59E0B" strokeWidth="2" strokeDasharray="4 4" fill="#F59E0B" fillOpacity="0.08" />
                    <text x="235" y="140" fill="#F59E0B" fontSize="13" fontWeight="bold" fontFamily="sans-serif">ЛК-1 (Лестница)</text>

                    {/* ЛК-2 near Axis 12 */}
                    <rect x="830" y="285" width="90" height="90" stroke="#F59E0B" strokeWidth="2" strokeDasharray="4 4" fill="#F59E0B" fillOpacity="0.08" />
                    <text x="845" y="335" fill="#F59E0B" fontSize="13" fontWeight="bold" fontFamily="sans-serif">ЛК-2 (Лестница)</text>

                    {/* Entrances */}
                    {/* Main Entrance left */}
                    <path d="M 50 160 L 50 200" stroke="#10B981" strokeWidth="8" />
                    <text x="65" y="185" fill="#10B981" fontSize="11" fontWeight="bold">Вход Главный</text>

                    {/* Emergency Exit right */}
                    <path d="M 950 310 L 950 350" stroke="#10B981" strokeWidth="8" />
                    <text x="860" y="375" fill="#10B981" fontSize="11" fontWeight="bold">Выход Эвакуационный</text>

                    {/* Structural Axis Lines & Labels */}
                    {/* Axes 1 to 13 */}
                    {[1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13].map((num, idx) => {
                      const posX = 50 + idx * (900 / 12);
                      return (
                        <g key={num}>
                          <line x1={posX} y1="35" x2={posX} y2="415" stroke="#334155" strokeWidth="1" strokeDasharray="2 4" />
                          <circle cx={posX} cy="25" r="11" fill="#1E293B" stroke="#64748B" strokeWidth="1" />
                          <text x={posX} y="29" fill="#94A3B8" fontSize="11" fontWeight="bold" textAnchor="middle">{num}</text>
                        </g>
                      );
                    })}

                    {/* Axes A, B, V */}
                    <g>
                      {/* Axis A */}
                      <line x1="30" y1="375" x2="970" y2="375" stroke="#334155" strokeWidth="1" strokeDasharray="2 4" />
                      <circle cx="20" cy="375" r="11" fill="#1E293B" stroke="#64748B" strokeWidth="1" />
                      <text x="20" y="379" fill="#94A3B8" fontSize="11" fontWeight="bold" textAnchor="middle">А</text>

                      {/* Axis B */}
                      <line x1="30" y1="240" x2="970" y2="240" stroke="#334155" strokeWidth="1" strokeDasharray="2 4" />
                      <circle cx="20" cy="240" r="11" fill="#1E293B" stroke="#64748B" strokeWidth="1" />
                      <text x="20" y="244" fill="#94A3B8" fontSize="11" fontWeight="bold" textAnchor="middle">Б</text>

                      {/* Axis V */}
                      <line x1="30" y1="75" x2="970" y2="75" stroke="#334155" strokeWidth="1" strokeDasharray="2 4" />
                      <circle cx="20" cy="75" r="11" fill="#1E293B" stroke="#64748B" strokeWidth="1" />
                      <text x="20" y="79" fill="#94A3B8" fontSize="11" fontWeight="bold" textAnchor="middle">В</text>
                    </g>

                    {/* Field of View (FOV) Cones */}
                    {showFov && CAMERAS_DATA.map((cam) => {
                      const posX = 50 + (cam.x / 100) * 900;
                      const posY = 60 + (cam.y / 100) * 330;
                      const isSel = selectedCam?.id === cam.id;

                      return (
                        <g key={`fov-${cam.id}`} transform={`translate(${posX}, ${posY}) rotate(${cam.fovAngle})`}>
                          <path
                            d="M 0 0 L -45 100 A 110 110 0 0 1 45 100 Z"
                            fill={isSel ? "url(#fovGradientActive)" : "url(#fovGradient)"}
                            opacity={isSel ? "0.6" : "0.35"}
                          />
                        </g>
                      );
                    })}

                    {/* SVG Gradients for FOV Cones */}
                    <defs>
                      <linearGradient id="fovGradient" x1="0" y1="0" x2="0" y2="1">
                        <stop offset="0%" stopColor="#3B82F6" stopOpacity="0.8" />
                        <stop offset="100%" stopColor="#3B82F6" stopOpacity="0" />
                      </linearGradient>
                      <linearGradient id="fovGradientActive" x1="0" y1="0" x2="0" y2="1">
                        <stop offset="0%" stopColor="#10B981" stopOpacity="0.9" />
                        <stop offset="100%" stopColor="#10B981" stopOpacity="0.1" />
                      </linearGradient>
                    </defs>
                  </svg>

                  {/* HTML Overlay Camera Markers */}
                  {CAMERAS_DATA.map((cam) => {
                    const isSel = selectedCam?.id === cam.id;
                    return (
                      <motion.button
                        key={cam.id}
                        onClick={() => setSelectedCam(cam)}
                        whileHover={{ scale: 1.25 }}
                        whileTap={{ scale: 0.95 }}
                        style={{ left: `${cam.x}%`, top: `${cam.y}%` }}
                        className={cn(
                          "absolute -translate-x-1/2 -translate-y-1/2 z-20 flex items-center justify-center rounded-full p-2 transition-all shadow-xl",
                          isSel
                            ? "bg-accent text-black ring-4 ring-accent/40 shadow-accent/50 scale-110"
                            : "bg-blue-600 text-white hover:bg-accent hover:text-black border border-white/20"
                        )}
                      >
                        <Camera size={14} />
                        <span className={cn(
                          "absolute top-7 whitespace-nowrap px-1.5 py-0.5 rounded text-[9px] font-bold font-mono border shadow-md",
                          isSel ? "bg-accent text-black border-accent" : "bg-black/90 text-white border-white/20"
                        )}>
                          {cam.id}
                        </span>
                      </motion.button>
                    );
                  })}
                </div>

                {/* Legend & Summary */}
                <div className="flex flex-wrap items-center justify-between text-[11px] text-muted pt-2 border-t border-white/10 gap-2">
                  <div className="flex items-center gap-4">
                    <span className="flex items-center gap-1.5"><span className="w-3 h-3 rounded-full bg-accent" /> Выбранная камера</span>
                    <span className="flex items-center gap-1.5"><span className="w-3 h-3 rounded-full bg-blue-600" /> Активная IP-камера</span>
                    <span className="flex items-center gap-1.5"><span className="w-3 h-3 rounded-full bg-amber-500/30 border border-amber-500" /> Лестница (ЛК)</span>
                  </div>
                  <span className="font-mono text-accent">Всего в проекте: 6 камер на этаж (18 суммарно на 3 этажа)</span>
                </div>
              </div>

              {/* Camera Inspector & Live Feed Panel */}
              <div className="glass-card p-4 md:p-6 space-y-6 flex flex-col justify-between">
                {selectedCam ? (
                  <div className="space-y-5">
                    <div className="flex items-center justify-between border-b border-white/10 pb-4">
                      <div className="space-y-1">
                        <span className="text-[10px] font-mono text-accent uppercase tracking-widest bg-accent/10 px-2 py-0.5 rounded border border-accent/20">
                          {selectedCam.id} — IP: {selectedCam.ip}
                        </span>
                        <h3 className="font-bold text-base md:text-lg leading-tight mt-1">{selectedCam.name}</h3>
                      </div>
                      <div className="w-3 h-3 rounded-full bg-accent animate-ping" />
                    </div>

                    {/* Simulated Live Video Stream Box */}
                    <div className="relative aspect-video bg-black rounded-xl overflow-hidden border border-white/10 group">
                      <div className="absolute inset-0 bg-gradient-to-t from-black/80 via-transparent to-black/30 z-10" />
                      <div className="absolute top-3 left-3 z-20 flex items-center gap-2">
                        <span className="flex items-center gap-1.5 px-2 py-0.5 bg-red-600 text-white font-bold text-[9px] uppercase tracking-wider rounded">
                          <span className="w-1.5 h-1.5 rounded-full bg-white animate-pulse" /> REC
                        </span>
                        <span className="text-[10px] font-mono text-white/80">{selectedCam.res}</span>
                      </div>
                      <div className="absolute bottom-3 left-3 z-20 text-[10px] font-mono text-muted">
                        ЗОНА: {selectedCam.zone}
                      </div>

                      {/* Simulated Camera Feed Graphics */}
                      <div className="w-full h-full flex flex-col items-center justify-center bg-slate-900/60 p-4 text-center space-y-2">
                        <Video size={36} className="text-accent/60 animate-pulse" />
                        <span className="text-xs font-mono text-accent/90">ПОТОК RTSP: ACTIVE (H.265+)</span>
                        <span className="text-[10px] text-muted">Видеонаблюдение объекта в осях 1-13</span>
                      </div>
                    </div>

                    {/* Specifications List */}
                    <div className="space-y-3 bg-white/[0.02] border border-white/5 p-4 rounded-xl text-xs">
                      <div className="flex justify-between border-b border-white/5 pb-2">
                        <span className="text-muted">Модель / Тип:</span>
                        <span className="font-semibold text-white">{selectedCam.type}</span>
                      </div>
                      <div className="flex justify-between border-b border-white/5 pb-2">
                        <span className="text-muted">Зона контроля:</span>
                        <span className="font-semibold text-accent">{selectedCam.zone}</span>
                      </div>
                      <div className="flex justify-between border-b border-white/5 pb-2">
                        <span className="text-muted">Угол обзора:</span>
                        <span className="font-semibold text-white">{selectedCam.angle}</span>
                      </div>
                      <div className="flex justify-between">
                        <span className="text-muted">Статус СОТ:</span>
                        <span className="font-semibold text-accent flex items-center gap-1">
                          <Check size={14} /> Исправна / Наблюдение
                        </span>
                      </div>
                    </div>
                  </div>
                ) : (
                  <div className="flex flex-col items-center justify-center h-full py-12 text-center text-muted">
                    <Camera size={40} className="mb-3 opacity-40" />
                    <p className="text-sm">Выберите камеру на схеме для просмотра</p>
                  </div>
                )}
              </div>
            </div>

            {/* Complete Specification Table (Камеры и Оборудование СОТ) */}
            <div className="glass-card p-4 md:p-6 space-y-4">
              <div className="flex flex-col sm:flex-row justify-between items-start sm:items-center gap-4 border-b border-white/10 pb-4">
                <div>
                  <h3 className="font-bold text-sm md:text-base uppercase tracking-wider flex items-center gap-2">
                    <Grid size={18} className="text-accent" /> Спецификация оборудования СОТ (Видеонаблюдение)
                  </h3>
                  <p className="text-muted text-xs">Согласно требованиям РД ППТ/26-15 СПС.СОУЭ.СКУД.АУПП.ПЗ</p>
                </div>
                <button
                  onClick={() => toast.success("Спецификация СОТ скопирована")}
                  className="px-3 py-2 bg-white/5 hover:bg-white/10 border border-white/10 rounded-xl text-xs font-bold transition-all flex items-center gap-2"
                >
                  <Download size={14} /> Скачать спецификацию
                </button>
              </div>

              <div className="overflow-x-auto">
                <table className="w-full text-left border-collapse">
                  <thead>
                    <tr className="text-[10px] uppercase tracking-widest text-muted border-b border-white/10 bg-white/[0.02]">
                      <th className="p-3 font-bold">№</th>
                      <th className="p-3 font-bold">Обозначение</th>
                      <th className="p-3 font-bold">Наименование и характеристика</th>
                      <th className="p-3 font-bold">Зона установки</th>
                      <th className="p-3 font-bold text-center">Кол-во (1 эт)</th>
                      <th className="p-3 font-bold text-center">Всего (3 этажа)</th>
                      <th className="p-3 font-bold text-right">Статус</th>
                    </tr>
                  </thead>
                  <tbody className="text-xs divide-y divide-white/5">
                    {CAMERAS_DATA.map((cam, idx) => (
                      <tr key={cam.id} className="hover:bg-white/[0.02] transition-colors cursor-pointer" onClick={() => setSelectedCam(cam)}>
                        <td className="p-3 font-mono text-muted">{idx + 1}</td>
                        <td className="p-3 font-bold text-accent font-mono">{cam.id}</td>
                        <td className="p-3 font-medium">{cam.name} — {cam.type}</td>
                        <td className="p-3 text-muted">{cam.zone}</td>
                        <td className="p-3 text-center font-mono font-bold">1 шт</td>
                        <td className="p-3 text-center font-mono font-bold text-accent">3 шт</td>
                        <td className="p-3 text-right">
                          <span className="inline-flex items-center gap-1.5 px-2.5 py-1 rounded-full text-[10px] font-bold bg-accent/10 text-accent border border-accent/20">
                            <span className="w-1.5 h-1.5 rounded-full bg-accent animate-pulse" /> Норма
                          </span>
                        </td>
                      </tr>
                    ))}
                  </tbody>
                </table>
              </div>
            </div>
          </div>
        )}

        {activeTab === 'dashboard' && (
          <div className="space-y-6">
            {/* Stats Grid */}
            <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4">
              <StatCard label="Очередь" value={dashboard?.queue_size || 0} icon={<Layers size={20} />} trend="+12%" color="text-accent" />
              <StatCard label="Обработано" value={(dashboard?.processed || 0).toLocaleString()} icon={<Activity size={20} />} trend="+5.4k" />
              <StatCard label="Источники" value={dashboard?.active_sources || 0} icon={<Globe size={20} />} />
              <StatCard label="Алерты" value={dashboard?.high_roi || 0} icon={<ShieldAlert size={20} />} color="text-white" />
            </div>

            {/* Charts Section */}
            <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
              <div className="lg:col-span-2 glass-card p-4 md:p-8 relative group overflow-hidden">
                <h3 className="font-bold text-sm uppercase tracking-[0.2em] mb-6 text-accent">Анализ нейронного трафика</h3>
                <div className="h-[300px]">
                  <ResponsiveContainer width="100%" height="100%">
                    <AreaChart data={timelineData}>
                      <CartesianGrid strokeDasharray="3 3" stroke="rgba(255,255,255,0.03)" />
                      <XAxis dataKey="name" stroke="rgba(255,255,255,0.3)" fontSize={10} />
                      <YAxis stroke="rgba(255,255,255,0.3)" fontSize={10} />
                      <Tooltip />
                      <Area type="monotone" dataKey="value" stroke="#10B981" fill="#10B981" fillOpacity={0.2} strokeWidth={2} />
                    </AreaChart>
                  </ResponsiveContainer>
                </div>
              </div>

              <div className="glass-card p-4 md:p-8">
                <h3 className="font-bold text-sm uppercase tracking-[0.2em] mb-6 text-accent">Распределение источников</h3>
                <div className="h-[240px]">
                  <ResponsiveContainer width="100%" height="100%">
                    <PieChart>
                      <Pie data={pieData} cx="50%" cy="50%" innerRadius={60} outerRadius={80} dataKey="value">
                        {pieData.map((entry, index) => (
                          <Cell key={`cell-${index}`} fill={COLORS[index % COLORS.length]} />
                        ))}
                      </Pie>
                      <Tooltip />
                    </PieChart>
                  </ResponsiveContainer>
                </div>
              </div>
            </div>
          </div>
        )}
      </main>
    </div>
  );
}

function NavButton({ children, active = false, onClick }: { children: React.ReactNode, active?: boolean, onClick?: () => void }) {
  return (
    <button 
      onClick={onClick}
      className={cn(
        "px-4 py-2 text-xs font-bold transition-all rounded-xl min-h-[40px] flex items-center",
        active ? "text-black bg-accent shadow-md shadow-accent/20" : "text-muted hover:text-white hover:bg-white/5"
      )}
    >
      {children}
    </button>
  );
}

function StatCard({ label, value, icon, trend, color = "text-white" }: { label: string, value: string | number, icon: React.ReactNode, trend?: string, color?: string }) {
  return (
    <div className="glass-card p-4 md:p-5 relative group">
      <div className="flex justify-between items-start mb-3">
        <div className="p-2 bg-white/5 rounded-lg border border-white/10 text-muted group-hover:text-white transition-colors">
          {icon}
        </div>
        {trend && (
          <span className="text-[10px] font-bold text-accent bg-accent/10 px-2 py-0.5 rounded-full border border-accent/20">
            {trend}
          </span>
        )}
      </div>
      <div>
        <p className="text-[10px] font-bold text-muted uppercase tracking-widest mb-1">{label}</p>
        <h3 className={cn("text-xl md:text-2xl font-bold font-mono tracking-tight", color)}>{value}</h3>
      </div>
    </div>
  );
}
