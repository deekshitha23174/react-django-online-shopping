
/*
function EventHandling(){
    let display=()=>{
        console.log('clicked me');
    }
    return(
        <div>
        <button onClick={display}>click me</button>
    </div>
    );
}
export default EventHandling;
*/
import '../css/EventHandling.css';
import {useState} from 'react';
function EventHandling(){
    let [x,setX]=useState(0);
    let changecnt=(event)=>{
        if(event.target.innerText=='+')
            setX(x+1);
        if(event.target.innerText=='-')
            setX(x-1);
    }
   return(

    <div className='eventhandling'>
        <button onClick={changecnt}>+</button>
        <p> {x}  </p>
        <button onClick={changecnt}>-</button>
    </div>
   );
}
export default EventHandling;