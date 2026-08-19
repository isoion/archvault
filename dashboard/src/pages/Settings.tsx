import React from 'react';
import { Card, CardContent, CardHeader, CardTitle, CardDescription } from '../components/ui/Card';
import { Button } from '../components/ui/Button';

export default function Settings() {
  return (
    <div className="p-8 space-y-8">
      <h1 className="text-3xl font-bold">Settings</h1>
      
      <div className="grid grid-cols-1 md:grid-cols-2 gap-8">
        <Card className="bg-gray-900 border-gray-800">
          <CardHeader>
            <CardTitle>API Keys</CardTitle>
            <CardDescription>Configure your service integrations</CardDescription>
          </CardHeader>
          <CardContent className="space-y-4">
            <div className="space-y-2">
              <label className="text-sm font-medium">Gemini API Key</label>
              <input type="password" value="************************" readOnly className="w-full bg-gray-950 border border-gray-800 rounded-md px-3 py-2 text-sm text-gray-400" />
            </div>
            <div className="space-y-2">
              <label className="text-sm font-medium">ElevenLabs API Key</label>
              <input type="password" value="************************" readOnly className="w-full bg-gray-950 border border-gray-800 rounded-md px-3 py-2 text-sm text-gray-400" />
            </div>
            <Button variant="outline" className="w-full mt-4">Update Keys</Button>
          </CardContent>
        </Card>

        <Card className="bg-gray-900 border-gray-800">
          <CardHeader>
            <CardTitle>Pipeline Preferences</CardTitle>
            <CardDescription>Default settings for new episodes</CardDescription>
          </CardHeader>
          <CardContent className="space-y-4">
            <div className="space-y-2">
              <label className="text-sm font-medium">Default Language</label>
              <select className="w-full bg-gray-950 border border-gray-800 rounded-md px-3 py-2 text-sm">
                <option value="en">English</option>
                <option value="es">Spanish</option>
                <option value="ko">Korean</option>
              </select>
            </div>
            <div className="space-y-2">
              <label className="text-sm font-medium">Voice Profile</label>
              <select className="w-full bg-gray-950 border border-gray-800 rounded-md px-3 py-2 text-sm">
                <option value="adam">Adam (Deep & Professional)</option>
                <option value="rachel">Rachel (Clear & Engaging)</option>
              </select>
            </div>
            <Button className="w-full mt-4">Save Preferences</Button>
          </CardContent>
        </Card>
      </div>
    </div>
  );
}
