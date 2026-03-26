export interface DashboardData {
  uptime_seconds: number;
  active_sources: number;
  queue_size: number;
  processed: number;
  high_roi: number;
  system_load: number;
  free_memory_mb: number;
  events_timeline: {
    labels: string[];
    data: number[];
  };
  sources_distribution: {
    labels: string[];
    data: number[];
  };
}

export interface ApiEvent {
  id: number;
  ts: number;
  type: string;
  source: string;
  title: string;
  repo: string;
  path: string;
  url: string;
  severity: number;
  action: string;
  content?: string; // Detailed content of the event
}
