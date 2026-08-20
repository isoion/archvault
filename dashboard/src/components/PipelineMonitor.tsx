import React from 'react';
import { useDashboardStore } from '../stores/dashboardStore';
import { cn } from '../lib/utils';
import { ArrowRight } from 'lucide-react';

const STAGES = ['Researcher', 'Fact-Check', 'Narrative', 'Visual', 'Production'];

export default function PipelineMonitor() {
  const { agentStatuses } = useDashboardStore();

  return (
    <div className="w-full bg-gray-950 p-6 rounded-xl border border-gray-800 flex items-center justify-between overflow-x-auto">
      {STAGES.map((stage, index) => {
        // Map stage to agent (simple mock logic)
        const agent = agentStatuses.find(a => a.name.includes(stage));
        const isWorking = agent?.status === 'working';
        const isCompleted = agent?.status === 'completed';

        return (
          <React.Fragment key={stage}>
            <div className="flex flex-col items-center space-y-2 min-w-[80px]">
              <div className={cn(
                "w-10 h-10 rounded-full flex items-center justify-center border-2 transition-colors",
                isWorking ? "border-blue-500 bg-blue-500/20 text-blue-500" :
                isCompleted ? "border-emerald-500 bg-emerald-500/20 text-emerald-500" :
                "border-gray-800 bg-gray-900 text-gray-500"
              )}>
                <span className="text-sm font-bold">{index + 1}</span>
              </div>
              <span className={cn(
                "text-xs font-medium whitespace-nowrap",
                (isWorking || isCompleted) ? "text-gray-200" : "text-gray-500"
              )}>
                {stage}
              </span>
            </div>
            
            {index < STAGES.length - 1 && (
              <div className="flex-1 mx-2 flex items-center">
                <div className={cn(
                  "h-0.5 w-full",
                  isCompleted ? "bg-emerald-500/50" : "bg-gray-800"
                )} />
                <ArrowRight className={cn(
                  "w-4 h-4 -ml-2",
                  isCompleted ? "text-emerald-500/50" : "text-gray-800"
                )} />
              </div>
            )}
          </React.Fragment>
        );
      })}
    </div>
  );
}
