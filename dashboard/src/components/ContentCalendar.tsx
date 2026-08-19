import React from 'react';
import { Card, CardContent, CardHeader, CardTitle } from './ui/Card';
import { Badge } from './ui/Badge';
import { Calendar as CalendarIcon } from 'lucide-react';
import { format, addDays, startOfWeek } from 'date-fns';

export default function ContentCalendar() {
  const startDate = startOfWeek(new Date());
  
  // Generate 14 days mock calendar
  const days = Array.from({ length: 14 }).map((_, i) => {
    const date = addDays(startDate, i);
    const hasPublish = i === 3 || i === 7 || i === 12;
    return {
      date,
      hasPublish,
      title: hasPublish ? \`Episode \${i}\` : null
    };
  });

  return (
    <Card className="bg-gray-900 border-gray-800">
      <CardHeader className="flex flex-row items-center justify-between pb-2">
        <CardTitle className="text-sm font-medium text-gray-400">Publish Schedule</CardTitle>
        <CalendarIcon className="w-4 h-4 text-gray-400" />
      </CardHeader>
      <CardContent>
        <div className="grid grid-cols-7 gap-2">
          {['Sun', 'Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat'].map(day => (
            <div key={day} className="text-center text-xs font-medium text-gray-500 py-1">
              {day}
            </div>
          ))}
          {days.map((day, i) => (
            <div 
              key={i} 
              className={\`aspect-square rounded flex flex-col items-center justify-center border \${
                day.hasPublish 
                  ? 'bg-blue-500/10 border-blue-500/50' 
                  : 'bg-gray-950 border-gray-800'
              }\`}
            >
              <span className={\`text-xs \${day.hasPublish ? 'text-blue-400 font-bold' : 'text-gray-500'}\`}>
                {format(day.date, 'd')}
              </span>
              {day.hasPublish && (
                <div className="w-1.5 h-1.5 rounded-full bg-blue-500 mt-1" />
              )}
            </div>
          ))}
        </div>
      </CardContent>
    </Card>
  );
}
