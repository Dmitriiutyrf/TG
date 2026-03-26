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
  ArrowUpRight,
  MoreHorizontal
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

export default function App() {
  const [dashboard, setDashboard] = useState<DashboardData | null>(null);
  const [events, setEvents] = useState<ApiEvent[]>([]);
  const [filter, setFilter] = useState<string>('all');
  const [search, setSearch] = useState<string>('');
  const [isConnected, setIsConnected] = useState(false);
  const [selectedEvent, setSelectedEvent] = useState<ApiEvent | null>(null);
  const [logs, setLogs] = useState<string[]>([]);
  const [activeTab, setActiveTab] = useState('dashboard');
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
      if (isRefreshing) toast.success("Данные обновлены");
    } catch (err) {
      console.error("Failed to fetch dashboard", err);
      toast.error("Ошибка обновления данных");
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
      addLog("СИСТЕМА: Соединение установлено.");
    };
    ws.onclose = () => {
      setIsConnected(false);
      addLog("СИСТЕМА: Соединение потеряно. Повтор...");
    };
    ws.onmessage = (event) => {
      const newEvent = JSON.parse(event.data);
      setEvents(prev => [newEvent, ...prev]);
      addLog(`СОБЫТИЕ: ${newEvent.title}`);
    };

    return () => ws.close();
  }, []);

  useEffect(() => {
    if (logContainerRef.current) {
      logContainerRef.current.scrollTop = logContainerRef.current.scrollHeight;
    }
  }, [logs]);

  const addLog = (msg: string) => {
    const timestamp = new Date().toLocaleTimeString();
    setLogs(prev => [...prev.slice(-49), `[${timestamp}] ${msg}`]);
  };

  const handleAction = async (id: number, action: string) => {
    try {
      const res = await fetch('/api/action', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ id, action })
      });
      if (res.ok) {
        setEvents(prev => prev.map(e => e.id === id ? { ...e, action } : e));
        addLog(`ДЕЙСТВИЕ: Событие #${id} -> ${action === 'validated' ? 'подтверждено' : 'проигнорировано'}`);
        toast.success(`Событие #${id} ${action === 'validated' ? 'подтверждено' : 'проигнорировано'}`);
        if (selectedEvent?.id === id) setSelectedEvent(null);
      }
    } catch (err) {
      console.error("Action failed", err);
      toast.error("Ошибка при выполнении действия");
    }
  };

  const handleExport = () => {
    toast.promise(
      new Promise((resolve) => setTimeout(resolve, 2000)),
      {
        loading: 'Подготовка отчета...',
        success: 'Отчет успешно экспортирован (CSV)',
        error: 'Ошибка экспорта',
      }
    );
    addLog("СИСТЕМА: Запущен экспорт данных.");
  };

  const clearLogs = () => {
    setLogs([]);
    addLog("СИСТЕМА: Консоль очищена.");
    toast.info("Консоль очищена");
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

  if (!dashboard) return (
    <div className="min-h-screen bg-bg flex items-center justify-center p-6">
      <div className="flex flex-col items-center gap-4 text-center">
        <RefreshCw className="animate-spin text-accent" size={40} />
        <p className="text-sm uppercase tracking-widest text-muted font-bold">Инициализация системы...</p>
      </div>
    </div>
  );

  return (
    <div className="min-h-screen bg-bg text-white selection:bg-accent selection:text-black pb-10">
      <Toaster theme="dark" position="top-right" richColors />
      {/* Background Grid */}
      <div className="fixed inset-0 subtle-grid pointer-events-none opacity-20" />

      {/* Navigation */}
      <nav className="sticky top-0 z-50 bg-bg/80 backdrop-blur-md border-b border-border">
        <div className="max-w-[1600px] mx-auto px-4 md:px-6 h-16 flex items-center justify-between">
          <div className="flex items-center gap-4 md:gap-8">
            <div className="flex items-center gap-3">
              <div className="w-8 h-8 bg-accent rounded-lg flex items-center justify-center shadow-lg shadow-accent/20">
                <Zap className="text-black" size={18} />
              </div>
              <span className="font-bold tracking-tight text-lg">HYDRA<span className="text-accent">OS</span></span>
            </div>
            <div className="hidden lg:flex items-center gap-1">
              <NavButton active={activeTab === 'dashboard'} onClick={() => setActiveTab('dashboard')}>Панель</NavButton>
              <NavButton active={activeTab === 'analytics'} onClick={() => {
                setActiveTab('analytics');
                toast.info("Раздел аналитики в разработке");
              }}>Аналитика</NavButton>
              <NavButton active={activeTab === 'recon'} onClick={() => {
                setActiveTab('recon');
                toast.info("Раздел разведки в разработке");
              }}>Разведка</NavButton>
              <NavButton active={activeTab === 'settings'} onClick={() => {
                setActiveTab('settings');
                toast.info("Настройки системы");
              }}>Настройки</NavButton>
            </div>
          </div>
          <div className="flex items-center gap-2 md:gap-4">
            <div className="flex items-center gap-2 px-2 md:px-3 py-1.5 bg-white/5 rounded-full border border-border">
              <div className={cn("w-1.5 h-1.5 rounded-full", isConnected ? "bg-accent animate-pulse" : "bg-red-500")} />
              <span className="text-[9px] md:text-[10px] uppercase tracking-wider font-bold opacity-70">
                {isConnected ? 'В сети' : 'Оффлайн'}
              </span>
            </div>
            <button 
              onClick={() => toast.info("Уведомлений нет")}
              className="p-2 hover:bg-white/5 rounded-lg transition-colors text-muted hover:text-white min-w-[40px] min-h-[40px] flex items-center justify-center"
            >
              <Bell size={20} />
            </button>
            <button 
              onClick={() => toast.info("Настройки системы")}
              className="p-2 hover:bg-white/5 rounded-lg transition-colors text-muted hover:text-white min-w-[40px] min-h-[40px] flex items-center justify-center"
            >
              <Settings size={20} />
            </button>
          </div>
        </div>
      </nav>

      <main className="relative z-10 max-w-[1600px] mx-auto px-4 md:px-6 py-6 md:py-8 space-y-6 md:space-y-8">
        {/* Header Section */}
        <div className="flex flex-col md:flex-row justify-between items-start md:items-end gap-6">
          <div className="space-y-1">
            <h1 className="text-3xl md:text-4xl font-bold tracking-tight">Обзор системы</h1>
            <p className="text-muted text-xs md:text-sm max-w-md">Мониторинг разведданных и анализ трафика в реальном времени по всем узлам.</p>
          </div>
          <div className="flex items-center gap-2 md:gap-3 w-full md:w-auto">
            <button 
              onClick={handleExport}
              className="flex-1 md:flex-none px-4 py-2.5 bg-white text-black text-xs font-bold rounded-lg hover:bg-white/90 transition-colors flex items-center justify-center gap-2 min-h-[44px]"
            >
              <Download size={16} /> Экспорт
            </button>
            <button 
              onClick={fetchDashboard}
              disabled={isRefreshing}
              className="flex-1 md:flex-none px-4 py-2.5 bg-white/5 border border-border text-xs font-bold rounded-lg hover:bg-white/10 transition-colors min-h-[44px] flex items-center justify-center gap-2 disabled:opacity-50"
            >
              <RefreshCw size={14} className={cn(isRefreshing && "animate-spin")} />
              {isRefreshing ? "Обновление..." : "Обновить"}
            </button>
          </div>
        </div>

        {/* Stats Grid */}
        <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4">
          <StatCard 
            label="Очередь" 
            value={dashboard.queue_size} 
            icon={<Layers size={20} />} 
            trend="+12%"
            color="text-accent"
          />
          <StatCard 
            label="Обработано" 
            value={dashboard.processed.toLocaleString()} 
            icon={<Activity size={20} />} 
            trend="+5.4k"
          />
          <StatCard 
            label="Источники" 
            value={dashboard.active_sources} 
            icon={<Globe size={20} />} 
          />
          <StatCard 
            label="Алерты" 
            value={dashboard.high_roi} 
            icon={<ShieldAlert size={20} />} 
            color={dashboard.high_roi > 0 ? "text-red-500" : "text-white"}
            isAlert={dashboard.high_roi > 0}
          />
        </div>

        {/* Charts Section */}
        <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
          <div className="lg:col-span-2 glass-card p-4 md:p-8 relative group overflow-hidden">
            <div className="absolute top-0 right-0 p-4 opacity-10 group-hover:opacity-30 transition-opacity">
              <Activity size={120} className="text-accent -rotate-12" />
            </div>
            <div className="flex items-center justify-between mb-8 relative z-10">
              <div className="space-y-1">
                <h3 className="font-bold text-sm uppercase tracking-[0.2em] flex items-center gap-3 text-accent">
                  <div className="w-2 h-2 bg-accent rounded-full animate-ping" />
                  Анализ нейронного трафика
                </h3>
                <p className="text-[10px] text-muted uppercase tracking-widest">Поток данных в реальном времени</p>
              </div>
              <div className="flex items-center gap-4">
                <div className="hidden sm:flex items-center gap-2 px-3 py-1 bg-accent/5 border border-accent/20 rounded-full text-[9px] font-bold text-accent uppercase tracking-widest">
                  <RefreshCw size={10} className="animate-spin" /> Live_Stream
                </div>
                <select className="bg-white/5 border border-border text-[9px] md:text-[10px] px-3 py-1.5 rounded-lg outline-none min-h-[32px] hover:border-accent/50 transition-colors cursor-pointer">
                  <option>24 часа</option>
                  <option>7 дней</option>
                </select>
              </div>
            </div>
            <div className="h-[300px] md:h-[350px] relative">
              <ResponsiveContainer width="100%" height="100%">
                <AreaChart data={timelineData} margin={{ top: 10, right: 10, left: -20, bottom: 0 }}>
                  <defs>
                    <linearGradient id="colorValue" x1="0" y1="0" x2="0" y2="1">
                      <stop offset="5%" stopColor="#10B981" stopOpacity={0.3}/>
                      <stop offset="50%" stopColor="#10B981" stopOpacity={0.1}/>
                      <stop offset="95%" stopColor="#10B981" stopOpacity={0}/>
                    </linearGradient>
                    <filter id="glow" x="-20%" y="-20%" width="140%" height="140%">
                      <feGaussianBlur stdDeviation="4" result="blur" />
                      <feComposite in="SourceGraphic" in2="blur" operator="over" />
                    </filter>
                  </defs>
                  <CartesianGrid strokeDasharray="3 3" stroke="rgba(255,255,255,0.03)" vertical={false} />
                  <XAxis 
                    dataKey="name" 
                    stroke="rgba(255,255,255,0.1)" 
                    fontSize={9} 
                    tickLine={false} 
                    axisLine={false} 
                    dy={10}
                    tick={{ fill: 'rgba(255,255,255,0.3)', fontWeight: 600 }}
                  />
                  <YAxis 
                    stroke="rgba(255,255,255,0.1)" 
                    fontSize={9} 
                    tickLine={false} 
                    axisLine={false} 
                    tick={{ fill: 'rgba(255,255,255,0.3)', fontWeight: 600 }}
                  />
                  <Tooltip 
                    content={<CustomAreaTooltip />}
                    cursor={{ stroke: 'rgba(16,185,129,0.2)', strokeWidth: 2 }}
                  />
                  <Area 
                    type="monotone" 
                    dataKey="value" 
                    stroke="#10B981" 
                    fillOpacity={1} 
                    fill="url(#colorValue)" 
                    strokeWidth={3} 
                    filter="url(#glow)"
                    animationDuration={2000}
                    activeDot={{ r: 6, fill: '#10B981', stroke: '#050505', strokeWidth: 2, shadow: '0 0 10px #10B981' }}
                  />
                </AreaChart>
              </ResponsiveContainer>
            </div>
          </div>

          <div className="glass-card p-4 md:p-8 flex flex-col relative group">
            <div className="absolute -top-20 -right-20 w-40 h-40 bg-accent/5 blur-[80px] rounded-full pointer-events-none" />
            <h3 className="font-bold text-sm uppercase tracking-[0.2em] mb-8 flex items-center gap-3 text-accent relative z-10">
              <Database size={16} /> Распределение узлов
            </h3>
            <div className="flex-1 flex flex-col justify-center">
              <div className="h-[220px] md:h-[240px] relative">
                <ResponsiveContainer width="100%" height="100%">
                  <PieChart>
                    <Pie
                      data={pieData}
                      cx="50%"
                      cy="50%"
                      innerRadius={isMobile ? 65 : 75}
                      outerRadius={isMobile ? 85 : 95}
                      paddingAngle={10}
                      dataKey="value"
                      stroke="none"
                      animationBegin={0}
                      animationDuration={1500}
                    >
                      {pieData.map((entry, index) => (
                        <Cell 
                          key={`cell-${index}`} 
                          fill={COLORS[index % COLORS.length]} 
                          className="hover:opacity-80 transition-opacity cursor-pointer"
                        />
                      ))}
                    </Pie>
                    <Tooltip content={<CustomPieTooltip />} />
                  </PieChart>
                </ResponsiveContainer>
                <div className="absolute inset-0 flex flex-col items-center justify-center pointer-events-none">
                  <motion.div 
                    initial={{ scale: 0.8, opacity: 0 }}
                    animate={{ scale: 1, opacity: 1 }}
                    transition={{ delay: 0.5, duration: 1 }}
                    className="text-center"
                  >
                    <span className="text-[9px] text-muted uppercase font-black tracking-[0.3em] block mb-1">Суммарно</span>
                    <span className="text-3xl font-bold tracking-tighter">100<span className="text-accent">%</span></span>
                  </motion.div>
                </div>
                {/* Decorative Rings */}
                <div className="absolute inset-0 flex items-center justify-center pointer-events-none">
                  <div className="w-[190px] h-[190px] border border-white/5 rounded-full animate-[spin_20s_linear_infinite]" />
                  <div className="absolute w-[230px] h-[230px] border border-dashed border-accent/10 rounded-full animate-[spin_30s_linear_infinite_reverse]" />
                </div>
              </div>
              <div className="mt-10 space-y-3">
                {pieData.map((item, i) => (
                  <motion.div 
                    key={i} 
                    initial={{ x: -20, opacity: 0 }}
                    animate={{ x: 0, opacity: 1 }}
                    transition={{ delay: 0.8 + (i * 0.1) }}
                    className="flex items-center justify-between p-3 bg-white/[0.02] border border-white/[0.03] rounded-xl hover:bg-white/[0.05] transition-colors group"
                  >
                    <div className="flex items-center gap-3">
                      <div className="w-2.5 h-2.5 rounded-full shadow-lg" style={{ backgroundColor: COLORS[i % COLORS.length], boxShadow: `0 0 10px ${COLORS[i % COLORS.length]}44` }} />
                      <span className="text-[11px] font-bold text-muted group-hover:text-white transition-colors">{item.name}</span>
                    </div>
                    <div className="flex items-center gap-3">
                      <div className="h-1 w-12 bg-white/5 rounded-full overflow-hidden hidden sm:block">
                        <div className="h-full bg-current opacity-30" style={{ width: `${item.value}%`, color: COLORS[i % COLORS.length] }} />
                      </div>
                      <span className="font-mono text-xs font-bold">{item.value}%</span>
                    </div>
                  </motion.div>
                ))}
              </div>
            </div>
          </div>
        </div>

        {/* Content Section */}
        <div className="grid grid-cols-1 xl:grid-cols-4 gap-6">
          {/* Events Table */}
          <div className="xl:col-span-3 glass-card">
            <div className="p-4 md:p-6 border-b border-border flex flex-col sm:flex-row justify-between items-start sm:items-center gap-4">
              <h3 className="font-bold text-xs md:text-sm uppercase tracking-wider">Поток данных</h3>
              <div className="flex flex-col sm:flex-row items-center gap-3 w-full sm:w-auto">
                <div className="relative w-full sm:w-64">
                  <Search className="absolute left-3 top-1/2 -translate-y-1/2 text-muted" size={14} />
                  <input 
                    type="text" 
                    placeholder="Поиск..." 
                    value={search}
                    onChange={(e) => setSearch(e.target.value)}
                    className="w-full bg-white/5 border border-border rounded-lg pl-9 pr-4 py-2 text-xs focus:outline-none focus:border-accent transition-colors min-h-[40px]"
                  />
                </div>
                <div className="flex bg-white/5 p-1 rounded-lg border border-border w-full sm:w-auto overflow-x-auto">
                  <FilterButton active={filter === 'all'} onClick={() => setFilter('all')}>Все</FilterButton>
                  <FilterButton active={filter === 'joins'} onClick={() => setFilter('joins')}>Входы</FilterButton>
                  <FilterButton active={filter === 'leaks'} onClick={() => setFilter('leaks')}>Утечки</FilterButton>
                </div>
              </div>
            </div>
            <div className="overflow-x-auto">
              <table className="w-full text-left min-w-[600px]">
                <thead>
                  <tr className="text-[9px] md:text-[10px] uppercase tracking-widest text-muted border-b border-border">
                    <th className="px-4 md:px-6 py-4 font-bold">Источник</th>
                    <th className="px-4 md:px-6 py-4 font-bold">Событие</th>
                    <th className="px-4 md:px-6 py-4 font-bold">Тип</th>
                    <th className="px-4 md:px-6 py-4 font-bold">Статус</th>
                    <th className="px-4 md:px-6 py-4 font-bold text-right">Действие</th>
                  </tr>
                </thead>
                <tbody className="text-xs md:text-sm">
                  {filteredEvents.map((event) => (
                    <tr 
                      key={event.id} 
                      onClick={() => setSelectedEvent(event)}
                      className="border-b border-border/50 hover:bg-white/[0.02] transition-colors cursor-pointer group"
                    >
                      <td className="px-4 md:px-6 py-4 font-medium text-muted group-hover:text-white transition-colors">{event.repo}</td>
                      <td className="px-4 md:px-6 py-4">
                        <div className="flex flex-col">
                          <span className="font-semibold">{event.title}</span>
                          <span className="text-[10px] text-muted">{new Date(event.ts).toLocaleTimeString()}</span>
                        </div>
                      </td>
                      <td className="px-4 md:px-6 py-4">
                        <Badge type={event.type}>{event.type === 'secret_leak' ? 'Утечка' : 'Вход'}</Badge>
                      </td>
                      <td className="px-4 md:px-6 py-4">
                        <StatusBadge status={event.action || 'pending'} />
                      </td>
                      <td className="px-4 md:px-6 py-4 text-right">
                        <div className="flex justify-end gap-2 opacity-0 group-hover:opacity-100 transition-opacity">
                          <button 
                            onClick={(e) => { e.stopPropagation(); handleAction(event.id, 'validated'); }}
                            className="p-2 hover:bg-accent/10 text-accent rounded transition-colors min-w-[36px] min-h-[36px] flex items-center justify-center"
                          >
                            <CheckCircle2 size={18} />
                          </button>
                          <button 
                            onClick={(e) => { e.stopPropagation(); handleAction(event.id, 'ignored'); }}
                            className="p-2 hover:bg-red-500/10 text-red-500 rounded transition-colors min-w-[36px] min-h-[36px] flex items-center justify-center"
                          >
                            <XCircle size={18} />
                          </button>
                        </div>
                      </td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          </div>

          {/* Console / Logs */}
          <div className="glass-card flex flex-col h-[400px] md:h-[600px] xl:h-auto">
            <div className="p-4 border-b border-border flex items-center justify-between bg-white/[0.02]">
              <h3 className="text-[10px] font-bold uppercase tracking-widest flex items-center gap-2">
                <Terminal size={14} className="text-accent" /> Системная консоль
              </h3>
              <button 
                onClick={clearLogs}
                className="text-[9px] font-bold text-muted hover:text-white transition-colors uppercase tracking-widest px-2 py-1 rounded hover:bg-white/5"
              >
                Очистить
              </button>
            </div>
            <div ref={logContainerRef} className="flex-1 overflow-y-auto p-4 font-mono text-[10px] md:text-[11px] space-y-2 bg-black/50">
              {logs.map((log, i) => (
                <div key={i} className="flex gap-3 opacity-70 hover:opacity-100 transition-opacity">
                  <span className="text-muted shrink-0 w-4">{i.toString().padStart(2, '0')}</span>
                  <span className={cn(
                    "break-all",
                    log.includes('СОБЫТИЕ') ? 'text-accent' : 
                    log.includes('СИСТЕМА') ? 'text-blue-400' : 
                    'text-white/60'
                  )}>{log}</span>
                </div>
              ))}
            </div>
            <div className="p-3 border-t border-border bg-white/[0.02] text-[9px] uppercase tracking-widest text-muted flex justify-between">
              <span>Буфер: 50/50</span>
              <span className="animate-pulse text-accent">Активна</span>
            </div>
          </div>
        </div>
      </main>

      {/* Event Details Modal */}
      <AnimatePresence>
        {selectedEvent && (
          <div className="fixed inset-0 z-[100] flex items-center justify-center p-4">
            <motion.div 
              initial={{ opacity: 0 }}
              animate={{ opacity: 1 }}
              exit={{ opacity: 0 }}
              onClick={() => setSelectedEvent(null)}
              className="absolute inset-0 bg-black/80 backdrop-blur-sm"
            />
            <motion.div 
              initial={{ opacity: 0, scale: 0.95, y: 20 }}
              animate={{ opacity: 1, scale: 1, y: 0 }}
              exit={{ opacity: 0, scale: 0.95, y: 20 }}
              className="relative glass-card w-full max-w-2xl shadow-2xl overflow-hidden max-h-[90vh] flex flex-col"
            >
              <div className="p-4 md:p-6 border-b border-border flex justify-between items-center bg-white/[0.02] shrink-0">
                <div className="flex items-center gap-3 md:gap-4">
                  <Badge type={selectedEvent.type}>{selectedEvent.type === 'secret_leak' ? 'Утечка' : 'Вход'}</Badge>
                  <span className="text-[9px] md:text-[10px] uppercase tracking-widest text-muted font-bold">Детали события</span>
                </div>
                <button onClick={() => setSelectedEvent(null)} className="p-2 hover:bg-white/5 rounded-lg transition-colors min-w-[40px] min-h-[40px] flex items-center justify-center">
                  <X size={20} />
                </button>
              </div>
              <div className="p-6 md:p-8 space-y-6 md:space-y-8 overflow-y-auto">
                <div>
                  <h2 className="text-2xl md:text-3xl font-bold tracking-tight mb-4">{selectedEvent.title}</h2>
                  <div className="flex flex-wrap gap-3 md:gap-4 text-[11px] md:text-xs text-muted">
                    <div className="flex items-center gap-2"><Clock size={14} /> {new Date(selectedEvent.ts).toLocaleString()}</div>
                    <div className="flex items-center gap-2"><Globe size={14} /> {selectedEvent.repo}</div>
                    <div className="flex items-center gap-2"><Lock size={14} /> Уровень: {selectedEvent.severity}</div>
                  </div>
                </div>

                <div className="space-y-3 md:space-y-4">
                  <h4 className="text-[9px] md:text-[10px] uppercase tracking-widest font-bold text-muted">Содержимое пакета</h4>
                  <div className="p-4 bg-black border border-border rounded-xl font-mono text-xs md:text-sm text-accent/80 leading-relaxed max-h-[150px] md:max-h-[200px] overflow-y-auto">
                    {selectedEvent.content || "Расширенные данные отсутствуют."}
                  </div>
                </div>

                <div className="flex flex-col sm:flex-row gap-3 md:gap-4 pt-4 shrink-0">
                  <a 
                    href={selectedEvent.url} 
                    target="_blank" 
                    rel="noopener noreferrer"
                    className="flex-1 px-6 py-3.5 bg-white/5 border border-border rounded-xl text-center text-xs font-bold hover:bg-white/10 transition-colors flex items-center justify-center gap-2 min-h-[48px]"
                  >
                    <ExternalLink size={14} /> Источник
                  </a>
                  <div className="flex gap-2 flex-1">
                    <button 
                      onClick={() => { handleAction(selectedEvent.id, 'ignored'); setSelectedEvent(null); }}
                      className="flex-1 px-4 py-3.5 bg-red-500/10 text-red-500 border border-red-500/20 rounded-xl text-xs font-bold hover:bg-red-500/20 transition-colors min-h-[48px]"
                    >
                      Игнор
                    </button>
                    <button 
                      onClick={() => { handleAction(selectedEvent.id, 'validated'); setSelectedEvent(null); }}
                      className="flex-1 px-4 py-3.5 bg-accent text-black rounded-xl text-xs font-bold hover:bg-accent-hover transition-colors min-h-[48px]"
                    >
                      Принять
                    </button>
                  </div>
                </div>
              </div>
            </motion.div>
          </div>
        )}
      </AnimatePresence>
    </div>
  );
}

function CustomAreaTooltip({ active, payload, label }: any) {
  if (active && payload && payload.length) {
    return (
      <div className="glass-card p-3 border-accent/30 bg-black/90 shadow-[0_0_20px_rgba(16,185,129,0.1)]">
        <p className="text-[10px] uppercase tracking-widest text-muted mb-2 font-bold">{label}</p>
        <div className="flex items-center gap-3">
          <div className="w-1.5 h-1.5 rounded-full bg-accent animate-pulse" />
          <span className="text-sm font-bold text-white">{payload[0].value.toLocaleString()}</span>
          <span className="text-[9px] text-accent font-bold uppercase tracking-tighter">пакетов/сек</span>
        </div>
      </div>
    );
  }
  return null;
}

function CustomPieTooltip({ active, payload }: any) {
  if (active && payload && payload.length) {
    return (
      <div className="glass-card p-3 border-white/20 bg-black/90 shadow-xl">
        <div className="flex items-center gap-2 mb-1">
          <div className="w-2 h-2 rounded-full" style={{ backgroundColor: payload[0].payload.fill || payload[0].color }} />
          <span className="text-[10px] uppercase tracking-widest font-bold text-white">{payload[0].name}</span>
        </div>
        <p className="text-lg font-bold text-accent">{payload[0].value}%</p>
      </div>
    );
  }
  return null;
}

function StatCard({ label, value, icon, trend, color = "text-white", isAlert = false }: { label: string, value: string | number, icon: React.ReactNode, trend?: string, color?: string, isAlert?: boolean }) {
  return (
    <div className={cn("glass-card p-4 md:p-5 relative group", isAlert && "border-red-500/30 bg-red-500/[0.02]")}>
      <div className="flex justify-between items-start mb-3 md:mb-4">
        <div className="p-2 bg-white/5 rounded-lg border border-border text-muted group-hover:text-white transition-colors">
          {icon}
        </div>
        {trend && (
          <span className="text-[9px] md:text-[10px] font-bold text-accent bg-accent/10 px-2 py-0.5 rounded-full">
            {trend}
          </span>
        )}
      </div>
      <div>
        <p className="stat-label mb-1">{label}</p>
        <h3 className={cn("stat-value text-xl md:text-2xl", color)}>{value}</h3>
      </div>
      {isAlert && (
        <div className="absolute top-0 right-0 p-2">
          <div className="w-1.5 h-1.5 bg-red-500 rounded-full animate-ping" />
        </div>
      )}
    </div>
  );
}

function NavButton({ children, active = false, onClick }: { children: React.ReactNode, active?: boolean, onClick?: () => void }) {
  return (
    <button 
      onClick={onClick}
      className={cn(
        "px-4 py-2 text-xs font-medium transition-colors rounded-lg min-h-[40px]",
        active ? "text-white bg-white/5" : "text-muted hover:text-white hover:bg-white/5"
      )}
    >
      {children}
    </button>
  );
}

function FilterButton({ children, active = false, onClick }: { children: React.ReactNode, active?: boolean, onClick: () => void }) {
  return (
    <button 
      onClick={onClick}
      className={cn(
        "px-4 py-2 text-[10px] font-bold uppercase tracking-wider transition-all rounded-md whitespace-nowrap min-h-[36px]",
        active ? "bg-white text-black shadow-sm" : "text-muted hover:text-white"
      )}
    >
      {children}
    </button>
  );
}

function Badge({ children, type }: { children: React.ReactNode, type: string }) {
  const isLeak = type === 'secret_leak';
  return (
    <span className={cn(
      "px-2 py-0.5 rounded text-[8px] md:text-[9px] font-bold uppercase tracking-widest border whitespace-nowrap",
      isLeak ? "bg-red-500/10 text-red-500 border-red-500/20" : "bg-blue-500/10 text-blue-400 border-blue-500/20"
    )}>
      {children}
    </span>
  );
}

function StatusBadge({ status }: { status: string }) {
  const isValidated = status === 'validated';
  const isIgnored = status === 'ignored';
  
  return (
    <div className="flex items-center gap-2">
      <div className={cn(
        "w-1.5 h-1.5 rounded-full",
        isValidated ? "bg-accent" : isIgnored ? "bg-red-500" : "bg-muted"
      )} />
      <span className={cn(
        "text-[9px] md:text-[10px] uppercase tracking-wider font-bold",
        isValidated ? "text-accent" : isIgnored ? "text-red-500" : "text-muted"
      )}>
        {status === 'validated' ? 'Принято' : status === 'ignored' ? 'Игнор' : 'Ожидание'}
      </span>
    </div>
  );
}

