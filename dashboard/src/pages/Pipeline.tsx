import React from 'react';
import { useDashboardStore } from '../stores/dashboardStore';
import AgentStatusCard from '../components/AgentStatusCard';
import PipelineMonitor from '../components/PipelineMonitor';
import { Card, CardContent, CardHeader, CardTitle } from '../components/ui/Card';

export default function Pipeline() {
  const { agentStatuses } = useDashboardStore();

  return (
    <div className="p-8 space-y-8">
      <div className="flex justify-between items-center">
        <h1 className="text-3xl font-bold">Pipeline Status</h1>
      </div>

      <div>
        <h2 className="text-lg font-medium mb-4 text-gray-300">Active Workflow</h2>
        <PipelineMonitor />
      </div>

      <div>
        <h2 className="text-lg font-medium mb-4 text-gray-300">Agent Network</h2>
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-4">
          {agentStatuses.map(agent => (
            <AgentStatusCard key={agent.name} agent={agent} />
          ))}
        </div>
      </div>

      <Card className="bg-gray-900 border-gray-800 mt-8">
        <CardHeader>
          <CardTitle>Kanban Board</CardTitle>
        </CardHeader>
        <CardContent>
          <div className="flex space-x-4 overflow-x-auto pb-4">
            {/* Simple mock Kanban */}
            {['To Do', 'In Progress', 'Review', 'Done'].map(column => (
              <div key={column} className="flex-1 min-w-[250px] bg-gray-950 p-4 rounded-lg border border-gray-800">
                <h3 className="font-medium text-sm text-gray-400 mb-4">{column}</h3>
                {column === 'In Progress' && (
                  <div className="bg-gray-900 p-3 rounded border border-gray-800 shadow-sm mb-2">
                    <p className="text-sm font-medium">Future of Space</p>
                    <p className="text-xs text-gray-500 mt-1">Script Generation</p>
                  </div>
                )}
                {column === 'Done' && (
                  <div className="bg-gray-900 p-3 rounded border border-gray-800 shadow-sm mb-2">
                    <p className="text-sm font-medium">History of AI</p>
                    <p className="text-xs text-gray-500 mt-1">Published</p>
                  </div>
                )}
              </div>
            ))}
          </div>
        </CardContent>
      </Card>
    </div>
  );
}
