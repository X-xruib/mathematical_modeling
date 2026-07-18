import math
import numpy as np
import matplotlib.pyplot as plt
import pandas as pd
def get_centerpoint(lis):
    area = 0.0
    x,y = 0.0,0.0
    a = len(lis)
    for i in range(a):
        lat = lis[i][0] #weidu
        lng = lis[i][1] #jingdu
        if i == 0:
            lat1 = lis[-1][0]
            lng1 = lis[-1][1]
        else:
            lat1 = lis[i-1][0]
            lng1 = lis[i-1][1]
        fg = (lat*lng1 - lng*lat1)/2.0
        area += fg
        x += fg*(lat+lat1)/3.0
        y += fg*(lng+lng1)/3.0
    x = x/area
    y = y/area
    return x,y
def return_zx(x,y,z,zx_x,zx_y,zx_z,m): #xyz 油箱的长宽高，zx_x,zx_y,zx_z 油箱中心坐标，m 油的质量
    temp_z=m/850.0/x/y
    z_temp=zx_z-z/2.0+temp_z/2.0
    return [zx_x,zx_y,z_temp]
def return_zx_dalt(x,y,z,zx_x,zx_y,zx_z,m,dalt): #dalt 俯仰角度
    a=[]
    flag=0 #判断多边形的形状
    dm_s=m/850.0/y
    #tempx,y,z 为最底下的 参考点坐标
    tempz=zx_z-z/2.0
    tempy=zx_y
    tempx=zx_x-x/2.0
    #第一种情况：判断是否为三棱柱
    dbx_x=math.sqrt(2*dm_s/math.tan(abs(dalt)*math.pi/180.0))
    dbx_z=dbx_x*abs(math.tan(abs(dalt)*math.pi/180.0))
    if((dbx_x<=x) and (dbx_z<=z)):
        if(dalt>0):
            a.append([tempx,tempz])
            a.append([tempx,tempz+dbx_z])
            a.append([tempx+dbx_x,tempz])
        else:
            a.append([tempx+x,tempz])
            a.append([tempx+x,tempz+dbx_z])
            a.append([tempx+x-dbx_x,tempz])
        flag=1
    #第三种情况：判断是否为 五棱柱
    if (flag==0):
        dm_s1=x*z-dm_s
        dbx_x=math.sqrt(2*dm_s1/math.tan(abs(dalt)*math.pi/180.0))
        dbx_z=dbx_x*math.tan(abs(dalt)*math.pi/180.0)
        if((dbx_x<=x) and (dbx_z<=z)):
            if(dalt>0):
                a.append([tempx,tempz])
                a.append([tempx+x,tempz])
                a.append([tempx+x,tempz+z-dbx_z])
                a.append([tempx+x-dbx_x,tempz+z])
                a.append([tempx,tempz+z])
            else:
                a.append([tempx,tempz])
                a.append([tempx,tempz+z-dbx_z])
                a.append([tempx+dbx_x,tempz+z])
                a.append([tempx+x,tempz+z])
                a.append([tempx+x,tempz])
            flag=3
    #第二种情况：四棱柱
    if (flag==0):
        dbx_z=(dm_s-0.5*x*x*abs(math.tan(abs(dalt)*math.pi/180.0)))/x
        a.append([tempx,tempz])
        a.append([tempx+x,tempz])
        if(dalt<0):
            a.append([tempx+x,tempz+dbx_z+x*abs(math.tan(abs(dalt)*math.pi/180.0))])
            a.append([tempx,tempz+dbx_z])
        else:
            a.append([tempx+x,tempz+dbx_z])
            a.append([tempx,tempz+dbx_z+x*abs(math.tan(abs(dalt)*math.pi/180.0))])
        flag=2
    xx,zz=get_centerpoint(a)
    return [xx,tempy,zz]
XX1=pd.read_excel("附件2-问题1数据.xlsx",sheet_name="油箱供油曲线")
XX2=pd.read_excel("附件2-问题1数据.xlsx",sheet_name="飞行器俯仰角")
p_ranliao=850 #燃料密度
m_fj=3000 #无燃料飞机质量
34
#读取供油曲线(kg/s)
ft1=XX1["1号油箱(kg/s)"].values
ft2=XX1["2号油箱(kg/s)"].values
ft3=XX1["3号油箱(kg/s)"].values
ft4=XX1["4号油箱(kg/s)"].values
ft5=XX1["5号油箱(kg/s)"].values
ft6=XX1["6号油箱(kg/s)"].values
#读取俯仰角度变化
f_dalt=XX2["飞行器俯仰角(度)"].values
#油箱长宽高参数
yx_x=[1.5,2.2,2.4,1.7,2.2,2.4] #长
yx_y=[0.9,0.8,1.1,1.3,1.2,1] #宽
yx_z=[0.3,1.1,0.9,1.2,1,0.5] #高
#油箱中心坐标
yz_x=[8.91304348,6.91304348,-1.68695652,3.11304348,-5.28695652,-2.08695652]
yz_y=[1.20652174,-1.39347826,1.20652174,0.60652174,-0.29347826,-1.49347826]
yz_z=[0.61669004,0.21669004,-0.28330996,-0.18330996,0.41669004,0.21669004]
#油箱初始油量
yc=[0.3,1.5,2.1,1.9,2.6,0.8]
yc_m=[] #初始油的质量
for i in range(len(yc)):
 yc_m.append(yc[i]*p_ranliao)
# 质心 x,y,z
Z_x=[]
Z_y=[]
Z_z=[]
for i in range(0,len(f_dalt)):
    #计算各个油箱的油量
    xyz_zb=[] #每个油箱的重心
    yxz_zx=[] #油箱系统的重心
    yc_m[0]-=ft1[i];yc_m[2]-=ft3[i]
    yc_m[3]-=ft4[i];yc_m[5]-=ft6[i]
    yc_m[1]-=ft2[i];yc_m[4]-=ft5[i]
    yc_m[1]+=ft1[i];yc_m[4]+=ft6[i]
    sum_m=yc_m[0]+yc_m[1]+yc_m[2]+yc_m[3]+yc_m[4]+yc_m[5] #油总质量
    if(f_dalt[i]==0):
        for j in range(0,len(yc_m)):
            xyz_zb.append(return_zx(yx_x[j],yx_y[j],yx_z[j],yz_x[j],yz_y[j],yz_z[j],yc_m[j]))
        x1=y1=z1=0
        for j in range(0,len(xyz_zb)):
            x1+=xyz_zb[j][0]*yc_m[j]
            y1+=xyz_zb[j][1]*yc_m[j]
            z1+=xyz_zb[j][2]*yc_m[j]
        yxz_zx.append(x1/(sum_m+m_fj))
        yxz_zx.append(y1/(sum_m+m_fj))
        yxz_zx.append(z1/(sum_m+m_fj))
    else:
        for j in range(0,len(yc_m)): 
            xyz_zb.append(return_zx_dalt(yx_x[j],yx_y[j],yx_z[j],yz_x[j],yz_y[j],yz_z[j],yc_m[j],f_dalt[i]))
        x1=y1=z1=0
        for j in range(0,len(xyz_zb)):
            x1+=xyz_zb[j][0]*yc_m[j]
            y1+=xyz_zb[j][1]*yc_m[j]
            z1+=xyz_zb[j][2]*yc_m[j]
        yxz_zx.append(x1/(sum_m+m_fj))
        yxz_zx.append(y1/(sum_m+m_fj))
        yxz_zx.append(z1/(sum_m+m_fj))
    Z_x.append(yxz_zx[0])
    Z_y.append(yxz_zx[1])
    Z_z.append(yxz_zx[2])
XX3=pd.DataFrame()
XX3["质心 x 坐标"]=Z_x
XX3["质心 y 坐标"]=Z_y
XX3["质心 z 坐标"]=Z_z
XX3.to_excel("重心坐标.xlsx")