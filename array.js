// let arr = [1, "hi",2,3 ,true];

// let r = arr.join(" ");
// console.log(r); 
// console.log(typeof r );

// console.log(typeof arr);


// let arr = [1,93,49,11,5]
// arr.splice(1,1,45)
// console.log(arr);


// 1] PUSH                => add eles at last          // modify original

let arr = [1,"hi"]
arr.push("namste", "Javascript")
console.log(arr);           // [ 1, 'hi', 'namste', 'Javascript' ]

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


