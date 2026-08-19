import React from 'react';
import { AgentStatus } from '../types';
import { Card, CardContent } from './ui/Card';
import { Bot, CheckCircle2, AlertCircle, Loader2 } from 'lucide-react';
import { cn } from '../lib/utils';

export default function AgentStatusCard({ agent }: { agent: AgentStatus }) {
  const isWorking = agent.status === 'working';
  const isCompleted = agent.status === 'completed';
  const isError = agent.status === 'error';

  return (
    <Card className="bg-gray-900 border-gray-800">
      <CardContent className="p-4">
        <div className="flex items-center justify-between mb-3">
          <div className="flex items-center space-x-2">
            <Bot className="w-5 h-5 text-gray-400" />
            <h3 className="font-medium text-sm">{agent.name}</h3>
          </div>
          {isWorking && <Loader2 className="w-4 h-4 text-blue-500 animate-spin" />}
          {isCompleted && <CheckCircle2 className="w-4 h-4 text-emerald-500" />}
          {isError && <AlertCircle className="w-4 h-4 text-red-500" />}
        </div>
        
        <p className="text-xs text-gray-400 mb-3 truncate">{agent.currentTask}</p>
        
        {isWorking && (
          <div className="w-full bg-gray-800 rounded-full h-1.5 mb-2">
            <div 
              className="bg-blue-500 h-1.5 rounded-full transition-all duration-500" 
              style={{ width: \`\${agent.progress}%\` }}
            />
          </div>
        )}
        
        <div className="flex justify-between items-center mt-2">
          <span className={cn(
            "text-xs px-2 py-0.5 rounded-full font-medium",
            isWorking ? "bg-blue-500/10 text-blue-500" :
            isCompleted ? "bg-emerald-500/10 text-emerald-500" :
            isError ? "bg-red-500/10 text-red-500" :
            "bg-gray-800 text-gray-400"
          )}>
            {agent.status.toUpperCase()}
          </span>
          <span className="text-[10px] text-gray-500">
            {new Date(agent.lastUpdated).toLocaleTimeString()}
          </span>
        </div>
      </CardContent>
    </Card>
  );
}
