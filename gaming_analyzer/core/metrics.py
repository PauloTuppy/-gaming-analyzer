"""
Performance Metrics Calculator
=============================

This module handles the calculation of detailed performance metrics
from replay data across all skill categories.
"""

import numpy as np
import logging
from typing import Dict, List, Any, Optional

from ..config.settings import AnalysisConfig

logger = logging.getLogger(__name__)

class PerformanceMetrics:
    """Calculates detailed performance metrics from replay data"""
    
    def __init__(self, config: AnalysisConfig):
        self.config = config
        logger.debug("PerformanceMetrics initialized")
    
    def calculate_aim_metrics(self, replay_data: Dict[str, Any]) -> Dict[str, float]:
        """Calculate comprehensive aim-related metrics"""
        shots_data = replay_data.get('shots', [])
        
        if not shots_data:
            logger.warning("No shot data available for aim metrics")
            return self._get_default_aim_metrics()
        
        logger.debug(f"Calculating aim metrics from {len(shots_data)} shots")
        
        # Basic accuracy metrics
        total_shots = len(shots_data)
        hits = sum(1 for shot in shots_data if shot.get('hit', False))
        headshots = sum(1 for shot in shots_data if shot.get('headshot', False))
        
        overall_accuracy = hits / total_shots if total_shots > 0 else 0
        headshot_rate = headshots / hits if hits > 0 else 0
        
        # Advanced metrics
        first_shot_accuracy = self._calculate_first_shot_accuracy(shots_data)
        tracking_accuracy = self._calculate_tracking_accuracy(shots_data)
        flick_accuracy = self._calculate_flick_accuracy(shots_data)
        consistency_score = self._calculate_accuracy_consistency(shots_data)
        pressure_accuracy = self._calculate_pressure_accuracy(shots_data)
        
        # Efficiency metrics
        shots_per_kill = total_shots / max(hits, 1)
        
        return {
            'overall_accuracy': overall_accuracy,
            'headshot_rate': headshot_rate,
            'first_shot_accuracy': first_shot_accuracy,
            'tracking_accuracy': tracking_accuracy,
            'flick_accuracy': flick_accuracy,
            'consistency_score': consistency_score,
            'shots_per_kill': min(shots_per_kill, 10.0),  # Cap at 10 for normalization
            'precision_under_pressure': pressure_accuracy
        }
    
    def calculate_positioning_metrics(self, replay_data: Dict[str, Any]) -> Dict[str, float]:
        """Calculate positioning and movement metrics"""
        position_data = replay_data.get('positions', [])
        death_data = replay_data.get('deaths', [])
        
        if not position_data:
            logger.warning("No position data available for positioning metrics")
            return self._get_default_positioning_metrics()
        
        logger.debug(f"Calculating positioning metrics from {len(position_data)} position points")
        
        # Core positioning metrics
        map_coverage = self._calculate_map_coverage(position_data)
        safe_positioning = self._calculate_safe_positioning(position_data, death_data)
        angle_advantage = self._calculate_angle_advantage(position_data)
        rotation_efficiency = self._calculate_rotation_efficiency(position_data)
        
        # Advanced positioning analysis
        predictability_score = self._calculate_predictability(position_data)
        crossfire_utilization = self._calculate_crossfire_usage(position_data)
        
        return {
            'map_coverage_score': map_coverage,
            'safe_positioning_score': safe_positioning,
            'angle_advantage_score': angle_advantage,
            'rotation_efficiency': rotation_efficiency,
            'predictability_score': predictability_score,
            'crossfire_utilization': crossfire_utilization
        }
    
    def calculate_decision_metrics(self, replay_data: Dict[str, Any]) -> Dict[str, float]:
        """Calculate decision-making quality metrics"""
        engagement_data = replay_data.get('engagements', [])
        utility_data = replay_data.get('utility_usage', [])
        
        if not engagement_data:
            logger.warning("No engagement data available for decision metrics")
            return self._get_default_decision_metrics()
        
        logger.debug(f"Calculating decision metrics from {len(engagement_data)} engagements")
        
        # Decision quality metrics
        engagement_decisions = self._evaluate_engagement_decisions(engagement_data)
        utility_decisions = self._evaluate_utility_decisions(utility_data)
        timing_decisions = self._evaluate_timing_decisions(replay_data)
        risk_management = self._assess_risk_management(engagement_data)
        situational_awareness = self._assess_situational_awareness(replay_data)
        decision_speed = self._calculate_decision_speed(replay_data)
        
        return {
            'engagement_decision_quality': engagement_decisions,
            'utility_decision_quality': utility_decisions,
            'timing_decision_quality': timing_decisions,
            'risk_management_score': risk_management,
            'situational_awareness': situational_awareness,
            'decision_speed': decision_speed
        }
    
    def calculate_resource_metrics(self, replay_data: Dict[str, Any]) -> Dict[str, float]:
        """Calculate resource management efficiency metrics"""
        economy_data = replay_data.get('economy', {})
        utility_data = replay_data.get('utility_usage', [])
        ammo_data = replay_data.get('ammo_usage', [])
        
        logger.debug("Calculating resource management metrics")
        
        # Resource efficiency metrics
        economy_efficiency = self._calculate_economy_efficiency(economy_data)
        utility_efficiency = self._calculate_utility_efficiency(utility_data)
        ammo_efficiency = self._calculate_ammo_efficiency(ammo_data)
        resource_prioritization = self._assess_resource_prioritization(replay_data)
        
        return {
            'economy_efficiency': economy_efficiency,
            'utility_efficiency': utility_efficiency,
            'ammo_efficiency': ammo_efficiency,
            'resource_prioritization': resource_prioritization
        }
    
    def calculate_mechanical_metrics(self, replay_data: Dict[str, Any]) -> Dict[str, float]:
        """Calculate mechanical skill execution metrics"""
        input_data = replay_data.get('inputs', [])
        movement_data = replay_data.get('movement', [])
        
        logger.debug("Calculating mechanical skill metrics")
        
        # Mechanical skill metrics
        reaction_time = self._calculate_reaction_times(input_data)
        movement_efficiency = self._assess_movement_efficiency(movement_data)
        input_precision = self._assess_input_precision(input_data)
        mechanical_consistency = self._assess_mechanical_consistency(input_data)
        
        return {
            'average_reaction_time': reaction_time,
            'movement_efficiency': movement_efficiency,
            'input_precision': input_precision,
            'mechanical_consistency': mechanical_consistency
        }
    
    # Aim metric calculation methods
    def _calculate_first_shot_accuracy(self, shots_data: List[Dict]) -> float:
        """Calculate accuracy of first shots in engagements"""
        first_shots = [shot for shot in shots_data if shot.get('first_shot', False)]
        if not first_shots:
            return 0.0
        
        hits = sum(1 for shot in first_shots if shot.get('hit', False))
        return hits / len(first_shots)
    
    def _calculate_tracking_accuracy(self, shots_data: List[Dict]) -> float:
        """Calculate accuracy during tracking scenarios"""
        tracking_shots = [shot for shot in shots_data if shot.get('tracking', False)]
        if not tracking_shots:
            return 0.0
        
        hits = sum(1 for shot in tracking_shots if shot.get('hit', False))
        return hits / len(tracking_shots)
    
    def _calculate_flick_accuracy(self, shots_data: List[Dict]) -> float:
        """Calculate accuracy of flick shots"""
        flick_shots = [shot for shot in shots_data if shot.get('flick', False)]
        if not flick_shots:
            return 0.0
        
        hits = sum(1 for shot in flick_shots if shot.get('hit', False))
        return hits / len(flick_shots)
    
    def _calculate_accuracy_consistency(self, shots_data: List[Dict]) -> float:
        """Calculate consistency of accuracy across the match"""
        # Group shots by time periods and calculate variance
        time_periods = {}
        for shot in shots_data:
            period = shot.get('timestamp', 0) // 30  # 30-second periods
            if period not in time_periods:
                time_periods[period] = []
            time_periods[period].append(shot.get('hit', False))
        
        period_accuracies = []
        for period_shots in time_periods.values():
            if period_shots:
                accuracy = sum(period_shots) / len(period_shots)
                period_accuracies.append(accuracy)
        
        if len(period_accuracies) < 2:
            return 1.0
        
        # Lower variance = higher consistency
        variance = np.var(period_accuracies)
        consistency = max(0, 1 - variance * 2)  # Scale variance to 0-1
        return consistency
    
    def _calculate_pressure_accuracy(self, shots_data: List[Dict]) -> float:
        """Calculate accuracy under pressure situations"""
        pressure_shots = [shot for shot in shots_data if shot.get('under_pressure', False)]
        if not pressure_shots:
            return 0.0
        
        hits = sum(1 for shot in pressure_shots if shot.get('hit', False))
        return hits / len(pressure_shots)
    
    # Positioning metric calculation methods
    def _calculate_map_coverage(self, position_data: List[Dict]) -> float:
        """Calculate how much of the map the player covered"""
        if not position_data:
            return 0.0
        
        # Simple implementation: unique grid cells visited
        grid_size = 50  # 50x50 unit grid cells
        visited_cells = set()
        
        for pos in position_data:
            x, y = pos.get('x', 0), pos.get('y', 0)
            grid_x, grid_y = int(x // grid_size), int(y // grid_size)
            visited_cells.add((grid_x, grid_y))
        
        # Normalize based on typical map coverage (assume 100 cells is good coverage)
        return min(len(visited_cells) / 100, 1.0)
    
    def _calculate_safe_positioning(self, position_data: List[Dict], death_data: List[Dict]) -> float:
        """Calculate how often the player was in safe positions"""
        if not position_data:
            return 0.0
        
        safe_positions = sum(1 for pos in position_data if pos.get('safe', False))
        return safe_positions / len(position_data)
    
    def _calculate_angle_advantage(self, position_data: List[Dict]) -> float:
        """Calculate how often the player had angle advantage"""
        if not position_data:
            return 0.0
        
        advantageous_positions = sum(1 for pos in position_data if pos.get('angle_advantage', False))
        return advantageous_positions / len(position_data)
    
    def _calculate_rotation_efficiency(self, position_data: List[Dict]) -> float:
        """Calculate efficiency of rotations and movement"""
        if len(position_data) < 2:
            return 0.0
        
        total_distance = 0
        efficient_moves = 0
        
        for i in range(1, len(position_data)):
            prev_pos = position_data[i-1]
            curr_pos = position_data[i]
            
            # Calculate distance moved
            dx = curr_pos.get('x', 0) - prev_pos.get('x', 0)
            dy = curr_pos.get('y', 0) - prev_pos.get('y', 0)
            distance = (dx**2 + dy**2)**0.5
            
            total_distance += distance
            
            # Check if move was efficient (had purpose)
            if curr_pos.get('purposeful_move', False):
                efficient_moves += 1
        
        if len(position_data) <= 1:
            return 0.0
        
        return efficient_moves / (len(position_data) - 1)
    
    def _calculate_predictability(self, position_data: List[Dict]) -> float:
        """Calculate how predictable the player's movement patterns are"""
        if len(position_data) < 3:
            return 0.5  # Neutral score
        
        # Simple implementation: check for repetitive patterns
        movement_vectors = []
        for i in range(1, len(position_data)):
            prev_pos = position_data[i-1]
            curr_pos = position_data[i]
            
            dx = curr_pos.get('x', 0) - prev_pos.get('x', 0)
            dy = curr_pos.get('y', 0) - prev_pos.get('y', 0)
            
            # Normalize direction
            distance = (dx**2 + dy**2)**0.5
            if distance > 0:
                movement_vectors.append((dx/distance, dy/distance))
        
        if len(movement_vectors) < 2:
            return 0.5
        
        # Calculate variance in movement directions (higher variance = less predictable)
        x_variance = np.var([v[0] for v in movement_vectors])
        y_variance = np.var([v[1] for v in movement_vectors])
        
        total_variance = x_variance + y_variance
        # Convert to unpredictability score (higher = less predictable = better)
        unpredictability = min(total_variance * 2, 1.0)
        
        return unpredictability
    
    def _calculate_crossfire_usage(self, position_data: List[Dict]) -> float:
        """Calculate utilization of crossfire positions"""
        if not position_data:
            return 0.0
        
        crossfire_positions = sum(1 for pos in position_data if pos.get('crossfire_position', False))
        return crossfire_positions / len(position_data)
    
    # Decision metric calculation methods
    def _evaluate_engagement_decisions(self, engagement_data: List[Dict]) -> float:
        """Evaluate quality of engagement decisions"""
        if not engagement_data:
            return 0.0
        
        good_engagements = sum(1 for eng in engagement_data if eng.get('good_decision', False))
        return good_engagements / len(engagement_data)
    
    def _evaluate_utility_decisions(self, utility_data: List[Dict]) -> float:
        """Evaluate quality of utility usage decisions"""
        if not utility_data:
            return 0.5  # Neutral score if no utility data
        
        effective_utility = sum(1 for util in utility_data if util.get('effective', False))
        return effective_utility / len(utility_data)
    
    def _evaluate_timing_decisions(self, replay_data: Dict[str, Any]) -> float:
        """Evaluate timing of decisions"""
        # Simple implementation based on engagement timing
        engagement_data = replay_data.get('engagements', [])
        if not engagement_data:
            return 0.5
        
        well_timed = sum(1 for eng in engagement_data if eng.get('well_timed', False))
        return well_timed / len(engagement_data)
    
    def _assess_risk_management(self, engagement_data: List[Dict]) -> float:
        """Assess risk management in engagements"""
        if not engagement_data:
            return 0.5
        
        # Calculate win rate in different risk scenarios
        high_risk_engagements = [eng for eng in engagement_data if eng.get('risk_level') == 'high']
        medium_risk_engagements = [eng for eng in engagement_data if eng.get('risk_level') == 'medium']
        low_risk_engagements = [eng for eng in engagement_data if eng.get('risk_level') == 'low']
        
        risk_scores = []
        
        for risk_group, weight in [(low_risk_engagements, 0.3), (medium_risk_engagements, 0.5), (high_risk_engagements, 0.2)]:
            if risk_group:
                wins = sum(1 for eng in risk_group if eng.get('won', False))
                win_rate = wins / len(risk_group)
                risk_scores.append(win_rate * weight)
        
        return sum(risk_scores) if risk_scores else 0.5
    
    def _assess_situational_awareness(self, replay_data: Dict[str, Any]) -> float:
        """Assess situational awareness based on various factors"""
        # Simple implementation based on available data
        engagement_data = replay_data.get('engagements', [])
        if not engagement_data:
            return 0.5
        
        # Check for awareness indicators
        aware_engagements = sum(1 for eng in engagement_data if eng.get('situationally_aware', False))
        return aware_engagements / len(engagement_data)
    
    def _calculate_decision_speed(self, replay_data: Dict[str, Any]) -> float:
        """Calculate speed of decision making"""
        engagement_data = replay_data.get('engagements', [])
        if not engagement_data:
            return 0.5
        
        decision_times = [eng.get('decision_time', 2.0) for eng in engagement_data if 'decision_time' in eng]
        if not decision_times:
            return 0.5
        
        avg_decision_time = sum(decision_times) / len(decision_times)
        # Convert to score (faster decisions = higher score, cap at 3 seconds)
        speed_score = max(0, min(1, (3.0 - avg_decision_time) / 2.0))
        
        return speed_score
    
    # Resource metric calculation methods
    def _calculate_economy_efficiency(self, economy_data: Dict[str, Any]) -> float:
        """Calculate economy management efficiency"""
        if not economy_data:
            return 0.5
        
        # Simple efficiency calculation
        money_spent = economy_data.get('money_spent', 0)
        money_earned = economy_data.get('money_earned', 0)
        
        if money_earned == 0:
            return 0.0
        
        efficiency = min(money_spent / money_earned, 1.0)
        return efficiency
    
    def _calculate_utility_efficiency(self, utility_data: List[Dict]) -> float:
        """Calculate utility usage efficiency"""
        if not utility_data:
            return 0.5
        
        effective_utilities = sum(1 for util in utility_data if util.get('effective', False))
        return effective_utilities / len(utility_data)
    
    def _calculate_ammo_efficiency(self, ammo_data: List[Dict]) -> float:
        """Calculate ammunition usage efficiency"""
        if not ammo_data:
            return 0.5
        
        total_shots = sum(usage.get('shots_fired', 0) for usage in ammo_data)
        total_hits = sum(usage.get('shots_hit', 0) for usage in ammo_data)
        
        if total_shots == 0:
            return 0.0
        
        return total_hits / total_shots
    
    def _assess_resource_prioritization(self, replay_data: Dict[str, Any]) -> float:
        """Assess resource prioritization decisions"""
        # Simple implementation based on available data
        return 0.6  # Default reasonable score
    
    # Mechanical skill calculation methods
    def _calculate_reaction_times(self, input_data: List[Dict]) -> float:
        """Calculate average reaction time"""
        if not input_data:
            return 300.0  # Default average reaction time in ms
        
        reaction_times = [inp.get('reaction_time', 300) for inp in input_data if 'reaction_time' in inp]
        if not reaction_times:
            return 300.0
        
        return sum(reaction_times) / len(reaction_times)
    
    def _assess_movement_efficiency(self, movement_data: List[Dict]) -> float:
        """Assess movement efficiency and technique"""
        if not movement_data:
            return 0.5
        
        efficient_movements = sum(1 for move in movement_data if move.get('efficient', False))
        return efficient_movements / len(movement_data)
    
    def _assess_input_precision(self, input_data: List[Dict]) -> float:
        """Assess precision of inputs"""
        if not input_data:
            return 0.5
        
        precise_inputs = sum(1 for inp in input_data if inp.get('precise', False))
        return precise_inputs / len(input_data)
    
    def _assess_mechanical_consistency(self, input_data: List[Dict]) -> float:
        """Assess consistency of mechanical execution"""
        if not input_data:
            return 0.5
        
        # Calculate variance in input timing/precision
        timing_values = [inp.get('timing_accuracy', 0.5) for inp in input_data if 'timing_accuracy' in inp]
        if len(timing_values) < 2:
            return 0.5
        
        variance = np.var(timing_values)
        consistency = max(0, 1 - variance * 2)  # Lower variance = higher consistency
        
        return consistency
    
    # Default metric methods for missing data
    def _get_default_aim_metrics(self) -> Dict[str, float]:
        """Return default aim metrics when no data is available"""
        return {
            'overall_accuracy': 0.0,
            'headshot_rate': 0.0,
            'first_shot_accuracy': 0.0,
            'tracking_accuracy': 0.0,
            'flick_accuracy': 0.0,
            'consistency_score': 0.0,
            'shots_per_kill': 10.0,
            'precision_under_pressure': 0.0
        }
    
    def _get_default_positioning_metrics(self) -> Dict[str, float]:
        """Return default positioning metrics when no data is available"""
        return {
            'map_coverage_score': 0.0,
            'safe_positioning_score': 0.0,
            'angle_advantage_score': 0.0,
            'rotation_efficiency': 0.0,
            'predictability_score': 0.5,
            'crossfire_utilization': 0.0
        }
    
    def _get_default_decision_metrics(self) -> Dict[str, float]:
        """Return default decision metrics when no data is available"""
        return {
            'engagement_decision_quality': 0.5,
            'utility_decision_quality': 0.5,
            'timing_decision_quality': 0.5,
            'risk_management_score': 0.5,
            'situational_awareness': 0.5,
            'decision_speed': 0.5
        }
