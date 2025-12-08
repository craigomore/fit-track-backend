import React from 'react'

export default function WorkoutCard({ workout }){
  return (
    <div className="card">
      <h4>{workout.id} — Exercise {workout.exercise_id}</h4>
      <div>Date: {new Date(workout.date).toLocaleString()}</div>
      <div>Sets: {workout.sets} x Reps: {workout.reps}</div>
      <div>Weight: {workout.weight}</div>
      <div style={{marginTop:6, color:'#334155'}}>{workout.notes}</div>
    </div>
  )
}
