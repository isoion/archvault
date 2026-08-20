import React from 'react';
import { useDashboardStore } from '../stores/dashboardStore';
import { Card, CardContent, CardHeader, CardTitle } from './ui/Card';
import { Badge } from './ui/Badge';
import { Search, ShieldCheck, FileText, Video, Mic, CheckCircle2, Clock, Sparkles, Copy, AlertTriangle } from 'lucide-react';

export default function StageOutputViewer() {
  const { stageOutputs, selectedTab, setSelectedTab } = useDashboardStore();

  const tabs = [
    { id: 'research', label: '1. 리서치 팩트시트', icon: Search, data: stageOutputs.research },
    { id: 'fact_checking', label: '2. 팩트체크 리포트', icon: ShieldCheck, data: stageOutputs.fact_checking },
    { id: 'script_writing', label: '3. 심리 타격 대본', icon: FileText, data: stageOutputs.script_writing },
    { id: 'visual_direction', label: '4. 3D 비주얼 컷', icon: Video, data: stageOutputs.visual_direction },
    { id: 'production', label: '5. 프로덕션 메타', icon: Mic, data: stageOutputs.production },
  ];

  return (
    <Card className="bg-gray-900 border-gray-800 mt-8">
      <CardHeader className="border-b border-gray-800 pb-4">
        <div className="flex items-center justify-between">
          <div className="flex items-center space-x-2">
            <Sparkles className="w-5 h-5 text-blue-400" />
            <CardTitle className="text-xl">실시간 단계별 산출물 뷰어 (Stage Outputs)</CardTitle>
          </div>
          <div className="text-xs text-gray-400">
            에이전트가 작업을 마치는 즉시 실시간으로 데이터가 표시됩니다
          </div>
        </div>

        {/* Tab Buttons */}
        <div className="flex space-x-2 mt-4 overflow-x-auto pb-1">
          {tabs.map((tab) => {
            const Icon = tab.icon;
            const hasData = !!tab.data;
            const isSelected = selectedTab === tab.id;

            return (
              <button
                key={tab.id}
                onClick={() => setSelectedTab(tab.id)}
                className={`flex items-center space-x-2 px-4 py-2.5 rounded-lg text-sm font-medium transition-all ${
                  isSelected
                    ? 'bg-blue-600 text-white shadow-lg shadow-blue-500/20'
                    : hasData
                    ? 'bg-gray-800 text-gray-200 hover:bg-gray-700'
                    : 'bg-gray-950 text-gray-500 hover:bg-gray-900'
                }`}
              >
                <Icon className="w-4 h-4" />
                <span>{tab.label}</span>
                {hasData && (
                  <span className="w-2 h-2 rounded-full bg-emerald-400 animate-pulse ml-1" />
                )}
              </button>
            );
          })}
        </div>
      </CardHeader>

      <CardContent className="pt-6">
        {/* TAB 1: RESEARCH */}
        {selectedTab === 'research' && (
          <div>
            {!stageOutputs.research ? (
              <EmptyState message="Chief Researcher가 리서치 팩트시트를 수집 대기 중입니다..." />
            ) : (
              <div className="space-y-4">
                <div className="flex items-center justify-between bg-gray-950 p-4 rounded-lg border border-gray-800">
                  <div>
                    <span className="text-xs text-gray-400">분석 주제</span>
                    <h3 className="text-lg font-bold text-blue-400">
                      {stageOutputs.research.topic || stageOutputs.research.raw_text || 'Research Data'}
                    </h3>
                  </div>
                  <Badge variant="outline" className="text-emerald-400 border-emerald-400/30">
                    리서치 완료
                  </Badge>
                </div>
                <div className="bg-gray-950 p-4 rounded-lg border border-gray-800 font-mono text-sm text-gray-300 whitespace-pre-wrap max-h-[400px] overflow-y-auto">
                  {typeof stageOutputs.research === 'object'
                    ? JSON.stringify(stageOutputs.research, null, 2)
                    : stageOutputs.research}
                </div>
              </div>
            )}
          </div>
        )}

        {/* TAB 2: FACT-CHECK */}
        {selectedTab === 'fact_checking' && (
          <div>
            {!stageOutputs.fact_checking ? (
              <EmptyState message="Fact-Checker가 교차 검증을 대기 중입니다..." />
            ) : (
              <div className="space-y-4">
                <div className="bg-gray-950 p-4 rounded-lg border border-gray-800 flex items-center justify-between">
                  <div className="flex items-center space-x-2">
                    <ShieldCheck className="w-5 h-5 text-emerald-400" />
                    <span className="font-semibold text-emerald-400">팩트체크 게이트웨이 통과</span>
                  </div>
                  <Badge variant="outline" className="text-blue-400 border-blue-400/30">
                    교차 검증 완료
                  </Badge>
                </div>
                <div className="bg-gray-950 p-4 rounded-lg border border-gray-800 font-mono text-sm text-gray-300 whitespace-pre-wrap max-h-[400px] overflow-y-auto">
                  {typeof stageOutputs.fact_checking === 'object'
                    ? JSON.stringify(stageOutputs.fact_checking, null, 2)
                    : stageOutputs.fact_checking}
                </div>
              </div>
            )}
          </div>
        )}

        {/* TAB 3: SCRIPT WRITING */}
        {selectedTab === 'script_writing' && (
          <div>
            {!stageOutputs.script_writing ? (
              <EmptyState message="Narrative Architect가 도파민 대본을 작성 대기 중입니다..." />
            ) : (
              <div className="space-y-4">
                {stageOutputs.script_writing.script_text ? (
                  <>
                    <div className="flex items-center justify-between bg-blue-950/40 p-4 rounded-lg border border-blue-800/50">
                      <div className="flex items-center space-x-3">
                        <FileText className="w-5 h-5 text-blue-400" />
                        <span className="font-bold text-blue-200">완성된 하이퍼 숏폼 대본</span>
                      </div>
                      <Badge className="bg-blue-600 text-white font-mono text-xs">
                        글자수: {stageOutputs.script_writing.script_text.length}자 (목표: 380~450자)
                      </Badge>
                    </div>

                    <div className="bg-gray-950 p-6 rounded-xl border border-gray-800 space-y-4">
                      <p className="text-base text-gray-100 leading-relaxed font-sans font-medium whitespace-pre-wrap">
                        {stageOutputs.script_writing.script_text}
                      </p>
                    </div>

                    {stageOutputs.script_writing.segments && (
                      <div className="grid grid-cols-1 md:grid-cols-2 gap-4 mt-4">
                        {stageOutputs.script_writing.segments.map((seg: any, idx: number) => (
                          <div key={idx} className="bg-gray-950 p-4 rounded-lg border border-gray-800/80">
                            <div className="flex items-center justify-between mb-2">
                              <Badge variant="outline" className="text-xs text-blue-400 border-blue-400/30">
                                {seg.type || `구간 ${idx + 1}`}
                              </Badge>
                              {seg.commentary && (
                                <span className="text-xs text-amber-400 font-medium">Hook: {seg.commentary}</span>
                              )}
                            </div>
                            <p className="text-sm text-gray-300 leading-relaxed">{seg.text}</p>
                            {seg.self_q_a && (
                              <div className="mt-2 text-xs bg-amber-500/10 text-amber-300 p-2 rounded border border-amber-500/20">
                                💡 60% 셀프문답: {seg.self_q_a}
                              </div>
                            )}
                          </div>
                        ))}
                      </div>
                    )}
                  </>
                ) : (
                  <div className="bg-gray-950 p-4 rounded-lg border border-gray-800 font-mono text-sm text-gray-300 whitespace-pre-wrap max-h-[400px] overflow-y-auto">
                    {JSON.stringify(stageOutputs.script_writing, null, 2)}
                  </div>
                )}
              </div>
            )}
          </div>
        )}

        {/* TAB 4: VISUAL DIRECTION */}
        {selectedTab === 'visual_direction' && (
          <div>
            {!stageOutputs.visual_direction ? (
              <EmptyState message="Visual Director가 3D 아이소메트릭 프롬프트를 렌더링 대기 중입니다..." />
            ) : (
              <div className="space-y-4">
                <div className="flex items-center justify-between bg-purple-950/30 p-4 rounded-lg border border-purple-800/40">
                  <div className="flex items-center space-x-2">
                    <Video className="w-5 h-5 text-purple-400" />
                    <span className="font-bold text-purple-200">Google Omni Flash 최적화 비주얼 컷</span>
                  </div>
                  <Badge className="bg-purple-600 text-white text-xs">
                    아이소메트릭 미니멀리즘 3D
                  </Badge>
                </div>

                {Array.isArray(stageOutputs.visual_direction) ? (
                  <div className="grid grid-cols-1 gap-4">
                    {stageOutputs.visual_direction.map((cut: any, idx: number) => (
                      <div key={idx} className="bg-gray-950 p-5 rounded-xl border border-gray-800 space-y-3">
                        <div className="flex items-center justify-between">
                          <Badge className="bg-gray-800 text-gray-200 text-xs font-mono">
                            CUT #{cut.cut_number || idx + 1}
                          </Badge>
                          <span className="text-xs text-gray-400 flex items-center space-x-1">
                            <Clock className="w-3.5 h-3.5 mr-1" />
                            {cut.duration_estimate_sec || 7}초 컷
                          </span>
                        </div>
                        <div className="bg-gray-900/80 p-3 rounded-lg border border-gray-800 text-xs text-blue-300 font-medium">
                          🗣️ 나레이션: "{cut.korean_script_segment}"
                        </div>
                        <div className="space-y-1">
                          <span className="text-xs font-medium text-purple-400">🎨 Image Prompt (3D Isometric):</span>
                          <p className="text-xs text-gray-300 bg-gray-900 p-3 rounded border border-gray-800 font-mono">
                            {cut.image_prompt_en}
                          </p>
                        </div>
                        {cut.motion_prompt_en && (
                          <div className="space-y-1">
                            <span className="text-xs font-medium text-emerald-400">🎥 Camera Motion:</span>
                            <p className="text-xs text-gray-400 bg-gray-900/50 p-2.5 rounded font-mono">
                              {cut.motion_prompt_en}
                            </p>
                          </div>
                        )}
                      </div>
                    ))}
                  </div>
                ) : (
                  <div className="bg-gray-950 p-4 rounded-lg border border-gray-800 font-mono text-sm text-gray-300 whitespace-pre-wrap max-h-[400px] overflow-y-auto">
                    {JSON.stringify(stageOutputs.visual_direction, null, 2)}
                  </div>
                )}
              </div>
            )}
          </div>
        )}

        {/* TAB 5: PRODUCTION */}
        {selectedTab === 'production' && (
          <div>
            {!stageOutputs.production ? (
              <EmptyState message="Production Coordinator가 최종 오디오 및 패키징 대기 중입니다..." />
            ) : (
              <div className="space-y-4">
                <div className="bg-gray-950 p-4 rounded-lg border border-gray-800 flex items-center justify-between">
                  <div className="flex items-center space-x-2">
                    <Mic className="w-5 h-5 text-emerald-400" />
                    <span className="font-bold text-emerald-400">최종 프로덕션 메타데이터 생성 완료</span>
                  </div>
                  <Badge variant="outline" className="text-emerald-400 border-emerald-400/30">
                    배포 준비 완료
                  </Badge>
                </div>
                <div className="bg-gray-950 p-4 rounded-lg border border-gray-800 font-mono text-sm text-gray-300 whitespace-pre-wrap max-h-[400px] overflow-y-auto">
                  {typeof stageOutputs.production === 'object'
                    ? JSON.stringify(stageOutputs.production, null, 2)
                    : stageOutputs.production}
                </div>
              </div>
            )}
          </div>
        )}
      </CardContent>
    </Card>
  );
}

function EmptyState({ message }: { message: string }) {
  return (
    <div className="flex flex-col items-center justify-center py-12 text-center text-gray-500">
      <Clock className="w-8 h-8 mb-3 text-gray-600 animate-spin" />
      <p className="text-sm font-medium">{message}</p>
      <span className="text-xs text-gray-600 mt-1">상단에서 [Start Pipeline]을 실행하면 순차적으로 생성됩니다</span>
    </div>
  );
}
