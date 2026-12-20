-- =====================================================================
-- Stack Prediction Analysis System - Phase 2 Database Schema
-- Database: Supabase (PostgreSQL)
-- Run this script in Supabase Dashboard -> SQL Editor -> New Query
-- =====================================================================

-- 1. technology_stacks
-- Stores core descriptive details about each technology stack.
CREATE TABLE IF NOT EXISTS public.technology_stacks (
    id BIGSERIAL PRIMARY KEY,
    stack_name TEXT NOT NULL UNIQUE,
    frontend TEXT NOT NULL,
    backend TEXT NOT NULL,
    database_name TEXT NOT NULL,
    programming_language TEXT NOT NULL,
    maintenance_difficulty TEXT,
    project_suitability TEXT,
    source_type TEXT DEFAULT 'Assigned Prototype Estimate (Not a real-world benchmark)',
    created_at TIMESTAMPTZ DEFAULT NOW()
);

-- 2. stack_metrics
-- Stores prototype scores and cost estimates linked to each stack.
CREATE TABLE IF NOT EXISTS public.stack_metrics (
    id BIGSERIAL PRIMARY KEY,
    stack_id BIGINT NOT NULL REFERENCES public.technology_stacks(id) ON DELETE CASCADE,
    performance_score NUMERIC(4,2) NOT NULL CHECK (performance_score >= 1 AND performance_score <= 10),
    scalability_score NUMERIC(4,2) NOT NULL CHECK (scalability_score >= 1 AND scalability_score <= 10),
    security_score NUMERIC(4,2) NOT NULL CHECK (security_score >= 1 AND security_score <= 10),
    development_cost NUMERIC(12,2) NOT NULL CHECK (development_cost > 0),
    complexity_level TEXT NOT NULL CHECK (complexity_level IN ('Low', 'Medium', 'High')),
    metric_source_type TEXT DEFAULT 'Assigned Prototype Estimate',
    created_at TIMESTAMPTZ DEFAULT NOW()
);

-- 3. project_requirements
-- Stores cleaned synthetic prototype project requirements for Phase 3 analysis.
CREATE TABLE IF NOT EXISTS public.project_requirements (
    id BIGSERIAL PRIMARY KEY,
    project_type TEXT NOT NULL,
    expected_users TEXT NOT NULL,
    budget TEXT NOT NULL CHECK (budget IN ('Low', 'Medium', 'High')),
    performance_requirement TEXT NOT NULL CHECK (performance_requirement IN ('Standard', 'High', 'Very High')),
    scalability_requirement TEXT NOT NULL CHECK (scalability_requirement IN ('Low', 'Moderate', 'High')),
    security_requirement TEXT NOT NULL CHECK (security_requirement IN ('Basic', 'Moderate', 'High')),
    recommended_stack_id BIGINT REFERENCES public.technology_stacks(id) ON DELETE SET NULL,
    suitability_score NUMERIC(5,2) CHECK (suitability_score >= 0 AND suitability_score <= 100),
    record_type TEXT DEFAULT 'synthetic_prototype',
    created_at TIMESTAMPTZ DEFAULT NOW()
);

-- Useful indexes for fast lookup in Phase 3 / Phase 4
CREATE INDEX IF NOT EXISTS idx_stack_metrics_stack_id ON public.stack_metrics(stack_id);
CREATE INDEX IF NOT EXISTS idx_project_requirements_stack ON public.project_requirements(recommended_stack_id);
CREATE INDEX IF NOT EXISTS idx_project_requirements_type ON public.project_requirements(project_type);
