// let arr = [1, "hi",2,3 ,true];

// let r = arr.join(" ");
// console.log(r); 
// console.log(typeof r );

// console.log(typeof arr);


// let arr = [1,93,49,11,5]
// arr.splice(1,1,45)
// console.log(arr);


// 1] PUSH                => add eles at last          // modify original

// let arr = [1,"hi"]
// arr.push("namste", "Javascript")
// console.log(arr);           // [ 1, 'hi', 'namste', 'Javascript' ]

// 2] pop()                 => remove last ele          // modify original
// arr.pop()
// console.log(arr);                // [ 1, 'hi', 'namste' ]
// console.log(arr.pop());      // Javascript

// 3] Unshift()             => add eles to staring          // modify original
// arr.unshift("java","r")
// console.log(arr);

// 4] Shift()                   => remove 1st ele           // modify original
// arr.shift()
// console.log(arr);

// 5] length                => length of arr
// console.log(arr.length);

// 6] forEach()         => to iterate on ele   // return undefined      // not-modify original
// const ne =arr.forEach((item,index)=>{
//     console.log(`${item} is on ${index} index `);
// })
// console.log(ne);                    //undefined

// 7] map()         => iterate on each ele and give new arr with modificaion
// const changeArr = arr.map((item)=>{
//     return item  
// })
// console.log(changeArr);                  //[ 1, 'hi', 'namste', 'Javascript' ]

//  8] filter()         => give new arr my matched condition

let num = [1,4,90,66]

// const filteredArr = num.filter(item =>{
//     if(item>50) return item
// })

// console.log(filteredArr);            // [ 90, 87, 66 ]

// const MapArr = num.map(item =>{
//     if(item>50) return item
// })

// console.log(MapArr);         // [ undefined,  undefined, undefined, undefined,90,87,66]

// console.log(num , "after");
// const newArr = [...num] 
// console.log(newArr, "after");

// num.push(100)
// console.log(num, "before");
// console.log(newArr, "before");


// let a = [1,2,3,4,"j",5,6, "hi","no"]

// const b = a.reverse()
// console.log(b);
// console.log(a);


// const b = a.slice(1,a.length-2)
// console.log(b);

