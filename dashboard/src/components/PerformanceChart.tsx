import React from 'react';
import { useDashboardStore } from '../stores/dashboardStore';
import { LineChart, Line, XAxis, YAxis, CartesianGrid, Tooltip, ResponsiveContainer, Legend } from 'recharts';

export default function PerformanceChart() {
  const { performanceData } = useDashboardStore();

  return (
    <div className="h-[300px] w-full">
      <ResponsiveContainer width="100%" height="100%">
        <LineChart data={performanceData} margin={{ top: 5, right: 20, bottom: 5, left: 0 }}>
          <CartesianGrid strokeDasharray="3 3" stroke="#374151" vertical={false} />
          <XAxis dataKey="date" stroke="#9CA3AF" fontSize={12} tickLine={false} axisLine={false} />
          <YAxis yAxisId="left" stroke="#9CA3AF" fontSize={12} tickLine={false} axisLine={false} />
          <YAxis yAxisId="right" orientation="right" stroke="#9CA3AF" fontSize={12} tickLine={false} axisLine={false} />
          <Tooltip 
            contentStyle={{ backgroundColor: '#111827', border: '1px solid #374151', borderRadius: '0.5rem' }}
            itemStyle={{ color: '#F9FAFB' }}
          />
          <Legend />
          <Line yAxisId="left" type="monotone" dataKey="views" name="Views" stroke="#3B82F6" strokeWidth={2} dot={false} activeDot={{ r: 6 }} />
          <Line yAxisId="left" type="monotone" dataKey="likes" name="Likes" stroke="#10B981" strokeWidth={2} dot={false} />
          <Line yAxisId="right" type="monotone" dataKey="ctr" name="CTR (%)" stroke="#F59E0B" strokeWidth={2} dot={false} />
        </LineChart>
      </ResponsiveContainer>
    </div>
  );
}
