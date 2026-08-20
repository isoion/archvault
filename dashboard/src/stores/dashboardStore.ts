import { create } from 'zustand';
import { Episode, AgentStatus, PipelineStats, CostData, PerformanceMetric } from '../types';

export interface StageOutputs {
  research?: any;
  fact_checking?: any;
  script_writing?: any;
  visual_direction?: any;
  production?: any;
}

interface DashboardState {
  episodes: Episode[];
  agentStatuses: AgentStatus[];
  pipelineStats: PipelineStats;
  costData: CostData;
  performanceData: PerformanceMetric[];
  stageOutputs: StageOutputs;
  selectedTab: string;
  setSelectedTab: (tab: string) => void;
  fetchEpisodes: () => void;
  startPipeline: (topic: string, format_type: string) => void;
  updateAgentStatus: (name: string, status: Partial<AgentStatus>) => void;
  connectWebSocket: () => void;
}

// Mock Data
const MOCK_EPISODES: Episode[] = [
  { id: '1', title: 'History of AI', status: 'completed', language: 'en', createdAt: new Date().toISOString(), cost: 12.50, views: 15000, ctr: 4.2 },
  { id: '2', title: 'Future of Space', status: 'in_progress', language: 'en', createdAt: new Date().toISOString(), cost: 5.20, views: 0, ctr: 0 },
];

const MOCK_AGENTS: AgentStatus[] = [
  { name: 'Chief Researcher', status: 'idle', currentTask: 'Waiting for trigger', progress: 0, lastUpdated: new Date().toISOString() },
  { name: 'Fact-Checker', status: 'idle', currentTask: 'Waiting for research', progress: 0, lastUpdated: new Date().toISOString() },
  { name: 'Narrative Architect', status: 'idle', currentTask: 'Waiting for verified facts', progress: 0, lastUpdated: new Date().toISOString() },
  { name: 'Visual Director', status: 'idle', currentTask: 'Waiting for script', progress: 0, lastUpdated: new Date().toISOString() },
  { name: 'Production Coordinator', status: 'idle', currentTask: 'Waiting for visual cuts', progress: 0, lastUpdated: new Date().toISOString() }
];

export const useDashboardStore = create<DashboardState>((set, get) => ({
  episodes: MOCK_EPISODES,
  agentStatuses: MOCK_AGENTS,
  pipelineStats: { total: 2, inProgress: 1, completed: 1, failed: 0 },
  costData: { daily: 17.70, monthly: 150.25, perEpisode: 10.50 },
  stageOutputs: {},
  selectedTab: 'research',
  setSelectedTab: (tab: string) => set({ selectedTab: tab }),
  performanceData: [
    { date: '2023-10-01', views: 5000, likes: 200, ctr: 3.5 },
    { date: '2023-10-02', views: 7500, likes: 350, ctr: 4.1 },
    { date: '2023-10-03', views: 15000, likes: 800, ctr: 4.5 },
  ],
  fetchEpisodes: () => {
    console.log('Fetching episodes...');
  },
  startPipeline: async (topic: string, format_type: string) => {
    console.log(`Starting ${format_type} pipeline for: ${topic}`);
    
    // Reset agent statuses to working/idle and clear previous outputs
    set((state) => ({
      stageOutputs: {},
      selectedTab: 'research',
      agentStatuses: state.agentStatuses.map(agent => ({
        ...agent,
        status: 'idle',
        progress: 0,
        currentTask: 'Waiting...'
      }))
    }));

    try {
      const res = await fetch('http://localhost:8000/api/pipeline/start', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ topic, format_type })
      });
      const data = await res.json();
      console.log('Pipeline started:', data);
    } catch (e) {
      console.error('Failed to start pipeline', e);
    }
  },
  updateAgentStatus: (name, statusUpdate) => set((state) => ({
    agentStatuses: state.agentStatuses.map(agent => 
      agent.name === name ? { ...agent, ...statusUpdate, lastUpdated: new Date().toISOString() } : agent
    )
  })),
  connectWebSocket: () => {
    console.log('Connecting WebSocket to ws://localhost:8000/ws...');
    const ws = new WebSocket('ws://localhost:8000/ws');
    
    ws.onmessage = (event) => {
      try {
        const data = JSON.parse(event.data);
        if (data.type === 'pipeline_update') {
          const { stage, status, message, data: payloadData } = data;
          
          let targetAgent = '';
          if (stage === 'research') targetAgent = 'Chief Researcher';
          if (stage === 'fact_checking') targetAgent = 'Fact-Checker';
          if (stage === 'script_writing') targetAgent = 'Narrative Architect';
          if (stage === 'visual_direction') targetAgent = 'Visual Director';
          if (stage === 'production') targetAgent = 'Production Coordinator';
          
          if (targetAgent) {
            get().updateAgentStatus(targetAgent, {
              status: status === 'started' ? 'working' : status === 'completed' ? 'completed' : 'idle',
              currentTask: message || (status === 'started' ? `Processing ${stage}...` : `Finished ${stage}`),
              progress: status === 'completed' ? 100 : status === 'started' ? 50 : 0
            });
          }

          // If stage completed with payload data, save to store and auto-switch tab
          if (payloadData && status === 'completed') {
            set((state) => ({
              stageOutputs: {
                ...state.stageOutputs,
                [stage]: payloadData
              },
              selectedTab: stage
            }));
          }
        }
      } catch (e) {
        console.error('WS parse error', e);
      }
    };

    ws.onclose = () => {
      console.log('WebSocket disconnected. Reconnecting in 3s...');
      setTimeout(() => get().connectWebSocket(), 3000);
    };
  }
}));
