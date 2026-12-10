# -*- coding: utf-8 -*-
"""
Created on Wed Dec 18 17:27:56 2024

@author: Pham Ngoc Chien
"""

import sys
from PyQt5.QtWidgets import QApplication, QColorDialog, QMainWindow, QSplitter, QTreeWidget, QSpacerItem, QSizePolicy, QTreeWidgetItem, QCheckBox, QFileDialog, QVBoxLayout, QTextEdit, QPushButton, QWidget, QLabel, QLineEdit, QDialog, QAction, QMessageBox, QScrollBar, QHeaderView, QMenu, QGridLayout
from sympy import *
from sympy.abc import x
import sympy as sp
from sympy import symbols,sqrt,evaluate,Subs,latex, Rational, expand, simplify, integrate
import random
import math
from sympy import Rational
from fractions import Fraction as frac
from random import randint
from PyQt5.QtGui import QTextCursor
from PyQt5.QtGui import QFont
import hashlib
import uuid
import os
from sympy import symbols, Eq, solve
import numpy as np
from PyQt5.QtGui import QIcon
from math import factorial
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QTextDocument
from subprocess import run, CalledProcessError
import shutil
from PyQt5.QtWidgets import QProgressBar
from docx import Document
from PyQt5 import QtGui
import re
import pandas as pd
from PyQt5.QtGui import QPixmap
import subprocess
import platform
import json
from decimal import Decimal, ROUND_HALF_UP
from PyQt5.QtWidgets import QComboBox, QPushButton, QVBoxLayout, QWidget
from PyQt5.QtWidgets import QApplication, QWidget, QVBoxLayout, QSpinBox, QTreeWidget, QTreeWidgetItem, QCheckBox, QTextEdit, QPushButton, QHBoxLayout
from random import randint, choice, shuffle
from sympy import latex
from fractions import Fraction
from collections import Counter
from random import sample
import warnings
warnings.filterwarnings("ignore", category=FutureWarning)
from sympy.abc import x, y, z, t
from math import degrees
from sympy import simplify, collect
from itertools import combinations
import itertools
from functools import wraps

def bt_dang20_p4_b2_c7_ds7(self):
    # Dạng 20: Ứng dụng thực tế - Lượng phân bón còn lại trong kho (Nông nghiệp)
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        def fmt_vn(val):
            s = str(round(val, 2))
            if '.' in s:
                s = s.rstrip('0').rstrip('.')
            return s.replace('.', ',')

        tuan_het = random.choice([5, 6, 8, 10])
        moi_tuan = random.choice([1.2, 1.5, 1.8, 2.5])
        tuan_dau = random.choice([2.5, 3.5, 4.5])
        con_sau_t1 = round(moi_tuan * tuan_het, 2)
        tong_dau = round(tuan_dau + con_sau_t1, 2)
        tuan_tinh = tuan_het - 2
        con_lai_tuan_tinh = round(con_sau_t1 - moi_tuan * tuan_tinh, 2)

        s_tong_dau = fmt_vn(tong_dau)
        s_tuan_dau = fmt_vn(tuan_dau)
        s_moi_tuan = fmt_vn(moi_tuan)
        s_con_sau_t1 = fmt_vn(con_sau_t1)
        s_da_phat_tinh = fmt_vn(round(moi_tuan * tuan_tinh, 2))
        s_con_lai_tinh = fmt_vn(con_lai_tuan_tinh)

        noidungcauhoi = ('''Một hợp tác xã nông nghiệp dự trữ $%s$ tấn phân bón để cung cấp cho các hộ xã viên trong vụ mùa. Trong tuần đầu tiên, hợp tác xã đã phát ra $%s$ tấn. Từ tuần thứ hai trở đi, trung bình mỗi tuần hợp tác xã phát đều đặn $%s$ tấn phân bón.\\*
a) Viết đa thức $K(x)$ biểu thị khối lượng phân bón còn lại trong kho (tính theo tấn) sau $x$ tuần kể từ tuần thứ hai. Xác định bậc, hệ số cao nhất và hệ số tự do của đa thức $K(x)$.\\*
b) Hỏi sau $%s$ tuần (kể từ tuần thứ hai), trong kho còn lại bao nhiêu tấn phân bón? Hợp tác xã sẽ phát hết lượng phân bón dự trữ sau bao nhiêu tuần kể từ tuần thứ hai?'''
                         % (s_tong_dau, s_tuan_dau, s_moi_tuan, tuan_tinh))

        loigiai = ('''\\begin{enumEX}[a)]{1}
\\item Sau tuần đầu tiên, lượng phân bón còn lại trong kho là: $%s - %s = %s$ (tấn).\\*
Trong $x$ tuần tiếp theo (kể từ tuần thứ hai), lượng phân bón phát ra là $%sx$ (tấn).\\*
Đa thức biểu thị khối lượng phân bón còn lại trong kho sau $x$ tuần kể từ tuần thứ hai là:\\*
$K(x) = %s - %sx = -%sx + %s$.\\*
Đa thức $K(x)$ có bậc là $1$, hệ số cao nhất là $-%s$ và hệ số tự do là $%s$.
\\item Thay $x = %s$ vào đa thức $K(x)$, ta được:\\*
$K(%s) = -%s \\cdot %s + %s = -%s + %s = %s$ (tấn).\\*
Vậy sau $%s$ tuần kể từ tuần thứ hai, trong kho còn lại $%s$ tấn phân bón.\\*
Khi hợp tác xã phát hết lượng phân bón dự trữ thì khối lượng phân bón còn lại bằng $0$, tức là $K(x) = 0$:\\*
$-%sx + %s = 0 \\Rightarrow %sx = %s \\Rightarrow x = %s$.\\*
Vậy hợp tác xã sẽ phát hết lượng phân bón dự trữ sau $%s$ tuần kể từ tuần thứ hai.
\\end{enumEX}'''
                   % (s_tong_dau, s_tuan_dau, s_con_sau_t1,
                      s_moi_tuan,
                      s_con_sau_t1, s_moi_tuan, s_moi_tuan, s_con_sau_t1,
                      s_moi_tuan, s_con_sau_t1,
                      tuan_tinh,
                      tuan_tinh, s_moi_tuan, tuan_tinh, s_con_sau_t1, s_da_phat_tinh, s_con_lai_tinh, s_con_lai_tinh,
                      tuan_tinh, s_con_lai_tinh,
                      s_moi_tuan, s_con_sau_t1, s_moi_tuan, s_con_sau_t1, tuan_het,
                      tuan_het))

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n\\loigiai{\n' +
               str(loigiai) + '\n}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
