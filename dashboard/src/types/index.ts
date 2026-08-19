export interface Episode {
  id: string;
  title: string;
  status: 'pending' | 'in_progress' | 'completed' | 'failed';
  language: string;
  createdAt: string;
  youtubeUrl?: string;
  cost: number;
  views: number;
  ctr: number;
}

export interface AgentStatus {
  name: string;
  status: 'idle' | 'working' | 'completed' | 'error';
  currentTask: string;
  progress: number;
  lastUpdated: string;
}

export interface PipelineStats {
  total: number;
  inProgress: number;
  completed: number;
  failed: number;
}

export interface CostData {
  daily: number;
  monthly: number;
  perEpisode: number;
}

export interface PerformanceMetric {
  date: string;
  views: number;
  likes: number;
  ctr: number;
}
