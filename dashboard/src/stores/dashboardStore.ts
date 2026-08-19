import { create } from 'zustand';
import { Episode, AgentStatus, PipelineStats, CostData, PerformanceMetric } from '../types';

interface DashboardState {
  episodes: Episode[];
  agentStatuses: AgentStatus[];
  pipelineStats: PipelineStats;
  costData: CostData;
  performanceData: PerformanceMetric[];
  fetchEpisodes: () => void;
  startPipeline: () => void;
  updateAgentStatus: (name: string, status: Partial<AgentStatus>) => void;
  connectWebSocket: () => void;
}

// Mock Data
const MOCK_EPISODES: Episode[] = [
  { id: '1', title: 'History of AI', status: 'completed', language: 'en', createdAt: new Date().toISOString(), cost: 12.50, views: 15000, ctr: 4.2 },
  { id: '2', title: 'Future of Space', status: 'in_progress', language: 'en', createdAt: new Date().toISOString(), cost: 5.20, views: 0, ctr: 0 },
];

const MOCK_AGENTS: AgentStatus[] = [
  { name: 'Topic Agent', status: 'idle', currentTask: 'Waiting for trigger', progress: 0, lastUpdated: new Date().toISOString() },
  { name: 'Research Agent', status: 'idle', currentTask: 'Waiting for topic', progress: 0, lastUpdated: new Date().toISOString() },
  { name: 'Script Agent', status: 'working', currentTask: 'Drafting script for "Future of Space"', progress: 45, lastUpdated: new Date().toISOString() },
  { name: 'Fact Check Agent', status: 'idle', currentTask: 'Waiting for script', progress: 0, lastUpdated: new Date().toISOString() },
  { name: 'Video Agent', status: 'idle', currentTask: 'Waiting for script', progress: 0, lastUpdated: new Date().toISOString() },
  { name: 'Audio Agent', status: 'idle', currentTask: 'Waiting for script', progress: 0, lastUpdated: new Date().toISOString() },
  { name: 'Edit Agent', status: 'idle', currentTask: 'Waiting for assets', progress: 0, lastUpdated: new Date().toISOString() },
  { name: 'Upload Agent', status: 'idle', currentTask: 'Waiting for final video', progress: 0, lastUpdated: new Date().toISOString() },
];

export const useDashboardStore = create<DashboardState>((set) => ({
  episodes: MOCK_EPISODES,
  agentStatuses: MOCK_AGENTS,
  pipelineStats: { total: 2, inProgress: 1, completed: 1, failed: 0 },
  costData: { daily: 17.70, monthly: 150.25, perEpisode: 10.50 },
  performanceData: [
    { date: '2023-10-01', views: 5000, likes: 200, ctr: 3.5 },
    { date: '2023-10-02', views: 7500, likes: 350, ctr: 4.1 },
    { date: '2023-10-03', views: 15000, likes: 800, ctr: 4.5 },
  ],
  fetchEpisodes: () => {
    // In a real app, this would be an API call
    console.log('Fetching episodes...');
  },
  startPipeline: () => {
    console.log('Starting pipeline...');
  },
  updateAgentStatus: (name, statusUpdate) => set((state) => ({
    agentStatuses: state.agentStatuses.map(agent => 
      agent.name === name ? { ...agent, ...statusUpdate, lastUpdated: new Date().toISOString() } : agent
    )
  })),
  connectWebSocket: () => {
    console.log('Connecting WebSocket...');
    // Real implementation would connect to ws://localhost:8000/ws
  }
}));
