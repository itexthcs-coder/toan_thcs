# -*- coding: utf-8 -*-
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
import shutil
import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QTableWidget, QTableWidgetItem, QVBoxLayout, QWidget
from PyQt5.QtCore import Qt
import qrcode
import json
import glob
import os
import platform
import subprocess
import hashlib
import base64
from datetime import datetime, timedelta
from PyQt5.QtWidgets import (QApplication, QDialog, QVBoxLayout, QLabel, QLineEdit, QPushButton, QMessageBox)
from sympy import symbols, solve, Lt
import re
import pyperclip
import warnings
warnings.filterwarnings("ignore", category=FutureWarning)

import google.generativeai as genai
from sympy.abc import x, y, z, t
import sys
import os
from PyQt5.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QPushButton, QLabel, QFileDialog, QMessageBox
)
from pdf2image import convert_from_path
from math import degrees
import openpyxl
from openpyxl import Workbook
from openpyxl.styles import Alignment, Font
from openpyxl.utils import get_column_letter
from sympy import simplify, collect
from itertools import combinations
import itertools
from PyQt5.QtCore import QSettings
import sys
import os
import platform
import subprocess
import hashlib
import time
from datetime import datetime, timedelta
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QDialog, QLabel, QLineEdit, 
    QPushButton, QComboBox, QCheckBox, QTextEdit, QVBoxLayout, 
    QHBoxLayout, QGridLayout, QMessageBox, QColorDialog,
    QSplashScreen, QProgressBar
)
from PyQt5.QtCore import Qt, QSettings, QThread, pyqtSignal
from PyQt5.QtGui import QIcon, QPixmap, QFont
from PyQt5.QtGui import QFont, QBrush, QColor
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QSplitter, QTreeWidget, QTreeWidgetItem, QTextEdit, QLabel, 
    QSpacerItem, QSizePolicy, QStackedWidget, QPushButton, QCheckBox, QSpinBox,
    QScrollArea
)
from PyQt5.QtWidgets import QCheckBox
from PyQt5.QtGui import QPainter, QColor, QPen
from PyQt5.QtCore import Qt, QPropertyAnimation, pyqtProperty
from functools import wraps
import re
import uuid
import json, base64
from datetime import datetime
from nacl.signing import VerifyKey
from nacl.encoding import HexEncoder
from nacl.exceptions import BadSignatureError
import sys
import numpy as np
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QPushButton, QDialog, 
    QVBoxLayout, QHBoxLayout, QTabWidget, QWidget, 
    QLabel, QSlider, QDoubleSpinBox, QGroupBox
)
from PyQt5.QtCore import Qt
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure
from mpl_toolkits.mplot3d import Axes3D

# Dạng 18 (Thực tế): Tính diện tích mái chòi nghỉ hình chóp tứ giác đều và số hộp ngói cần mua
def bt_dang18_p4_b2_c10_hh8(self):
    lisdang = ['1']
    dang = random.choice(lisdang)
    
    if dang == '1':
        configs = [
            (Decimal('1.5'), Decimal('2.0'), Decimal('2.5')),
            (Decimal('2.4'), Decimal('1.0'), Decimal('2.6')),
            (Decimal('3.0'), Decimal('1.6'), Decimal('3.4')),
            (Decimal('1.6'), Decimal('1.2'), Decimal('2.0'))
        ]
        h, half_a, d = random.choice(configs)
        a = 2 * half_a
        p = 2 * a
        S_xq = p * d
        ngoi_per_m2 = random.choice([22, 24, 25])
        vien_per_hop = 10
        tong_vien = int(S_xq * Decimal(str(ngoi_per_m2)))
        so_hop = math.ceil(tong_vien / vien_per_hop)
        
        def fmt(val):
            s = format(val, 'f')
            if '.' in s:
                s = s.rstrip('0').rstrip('.')
            return s.replace('.', ',')
            
        str_a = fmt(a)
        str_half_a = fmt(half_a)
        str_h = fmt(h)
        str_d = fmt(d)
        str_p = fmt(p)
        str_Sxq = fmt(S_xq)
        
        noidungcauhoi = ('''Một chòi nghỉ trong công viên có phần mái lợp ngói dạng hình chóp tứ giác đều với cạnh đáy dài $%s\\text{ m}$, chiều cao từ đỉnh mái xuống mặt phẳng trần là $%s\\text{ m}$.\\
a) Tính diện tích bề mặt mái cần lợp ngói.\\
b) Biết mỗi mét vuông mái cần sử dụng $%s$ viên ngói và ngói được bán theo hộp, mỗi hộp có $%s$ viên. Hỏi chủ đầu tư cần mua tối thiểu bao nhiêu hộp ngói để lợp kín phần mái chòi đó?
\\begin{center}
\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]
\\coordinate (A) at (0,0);
\\coordinate (B) at (-1.5,-1.5);
\\coordinate (C) at (2.8,-1.5);
\\coordinate (D) at (4.3,0);
\\coordinate (O) at ($(A)!0.5!(C)$);
\\coordinate (S) at ($(O)+(0,3.6)$);
\\coordinate (H) at ($(C)!0.5!(D)$);
\\draw[line width=1pt] (S)--(B)--(C)--(D)--cycle (S)--(C) (S)--(H);
\\draw[line width=1pt, dashed] (B)--(A)--(D) (A)--(C) (B)--(D) (S)--(A) (S)--(O) (O)--(H);
\\draw[line width=1pt] ($(H)!0.22cm!(S)$)--($(H)!0.22cm!(S)+(D)-(H)$)--($(H)!0.22cm!(D)$);
\\fill (A) circle (1pt) node[above left] {$A$};
\\fill (B) circle (1pt) node[below left] {$B$};
\\fill (C) circle (1pt) node[below right] {$C$};
\\fill (D) circle (1pt) node[right] {$D$};
\\fill (O) circle (1pt) node[below] {$O$};
\\fill (S) circle (1pt) node[above] {$S$};
\\fill (H) circle (1pt) node[below right] {$H$};
\\end{tikzpicture}
\\end{center}'''
                         % (str_a, str_h, ngoi_per_m2, vien_per_hop))
        
        loigiai = ('''\\begin{enumEX}[a)]{1}
\\item Mô hình hóa phần mái chòi nghỉ là hình chóp tứ giác đều $S.ABCD$ có cạnh đáy $a = %s\\text{ m}$ và chiều cao $SO = %s\\text{ m}$.\\
- Gọi $H$ là trung điểm của cạnh $CD$, ta có $OH = \\dfrac{%s}{2} = %s\\text{ (m)}$.\\
- Áp dụng định lí Pythagore cho tam giác $SOH$ vuông tại $O$, độ dài trung đoạn $d = SH$ của mái chóp là:\\
$d = \\sqrt{SO^2 + OH^2} = \\sqrt{%s^2 + %s^2} = \\sqrt{%s} = %s\\text{ (m)}$.\\
- Nửa chu vi đáy của mái chòi là $p = \\dfrac{4 \\cdot %s}{2} = %s\\text{ (m)}$.\\
- Diện tích bề mặt mái cần lợp ngói (diện tích xung quanh hình chóp) là:\\
$S_{xq} = p \\cdot d = %s \\cdot %s = %s\\text{ (m}^2\\text{)}$.
\\item Số viên ngói cần dùng để lợp kín diện tích $%s\\text{ m}^2$ mái là:\\
$%s \\cdot %s = %s\\text{ (viên)}$.\\
- Vì mỗi hộp có $%s$ viên ngói nên ta có phép chia: $%s : %s = %s$.\\
Do đó, chủ đầu tư cần mua tối thiểu $%s$ hộp ngói để lợp kín phần mái chòi.
\\end{enumEX}'''
                   % (str_a, str_h, str_a, str_half_a, str_h, str_half_a, fmt(d**2), str_d, str_a, str_p, str_p, str_d, str_Sxq, str_Sxq, str_Sxq, ngoi_per_m2, tong_vien, vien_per_hop, tong_vien, vien_per_hop, fmt(Decimal(tong_vien)/Decimal(vien_per_hop)), so_hop))

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n\\loigiai{\n' +
               str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
