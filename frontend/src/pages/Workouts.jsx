import React, { useEffect, useState } from 'react'
import WorkoutCard from '../components/WorkoutCard'
import axios from 'axios'

export default function Workouts(){
  const [workouts, setWorkouts] = useState([])

  useEffect(()=>{
    axios.get('http://127.0.0.1:8000/workouts')
      .then(r=> setWorkouts(r.data))
      .catch(e=> console.error(e))
  },[])

  return (
    <div>
      <h2>Workouts</h2>
      <div className="workout-grid">
        {workouts.map(w => <WorkoutCard key={w.id} workout={w} />)}
      </div>
    </div>
  )
}
