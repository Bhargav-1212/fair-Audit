import React from 'react';
import { RAGBadge } from './RAGBadge';
import { HelpCircle } from 'lucide-react';
import clsx from 'clsx';

export const MetricCard = ({ title, score, description, className }) => {
    return (
        <div className={clsx("card-layer p-6 space-y-3", className)}>
            <p className="headline-small">{title}</p>
            <div className="flex items-baseline space-x-1">
                <span className="text-4xl font-extrabold tracking-tighter text-on-surface">
                    {(score !== undefined && score !== null) ? score.toFixed(2) : '-.--'}
                </span>
                <span className="text-lg text-on-surface-variant">/1.00</span>
            </div>
            
            {/* Visual range indicator like in the design */}
            <div className="h-1.5 w-full bg-surface-container-highest rounded-full overflow-hidden">
                <div 
                    className={clsx(
                        "h-full transition-all duration-500",
                        score > 0.9 ? "bg-secondary" : score > 0.8 ? "bg-warning" : "bg-error"
                    )}
                    style={{ width: `${(score || 0) * 100}%` }}
                ></div>
            </div>
            
            <p className="text-xs font-medium text-on-surface-variant leading-tight">
                {description}
            </p>
        </div>
    );
};
