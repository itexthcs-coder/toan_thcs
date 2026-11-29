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

# Dạng 17 (Thực tế): Tính sức chứa và chi phí gia công chiếc phễu công nghiệp hình chóp tứ giác đều
def bt_dang17_p4_b2_c10_hh8(self):
    lisdang = ['1']
    dang = random.choice(lisdang)
    
    if dang == '1':
        # Dùng đơn vị mét với số thập phân đẹp: (h, half_a, d) = (0.8, 0.6, 1.0) hoặc (1.2, 0.5, 1.3) hoặc (1.5, 0.8, 1.7)
        configs = [
            (Decimal('0.8'), Decimal('0.6'), Decimal('1.0')),
            (Decimal('1.2'), Decimal('0.5'), Decimal('1.3')),
            (Decimal('1.5'), Decimal('0.8'), Decimal('1.7')),
            (Decimal('2.4'), Decimal('0.7'), Decimal('2.5'))
        ]
        h, half_a, d = random.choice(configs)
        a = 2 * half_a
        don_gia = random.choice([400000, 450000, 500000])
        hao_hut = random.choice([5, 10])
        
        S_day = a * a
        V = (S_day * h) / Decimal('3')
        p = 2 * a
        S_xq = p * d
        S_thuc_te = S_xq * (Decimal('100') + Decimal(str(hao_hut))) / Decimal('100')
        chi_phi = int(S_thuc_te * Decimal(str(don_gia)))
        
        def fmt(val):
            s = str(val.normalize())
            if 'E' in s or 'e' in s:
                s = format(val, 'f')
            if '.' in s:
                s = s.rstrip('0').rstrip('.')
            return s.replace('.', ',')
            
        str_a = fmt(a)
        str_half_a = fmt(half_a)
        str_h = fmt(h)
        str_d = fmt(d)
        str_Sday = fmt(S_day)
        str_V = fmt(V)
        str_p = fmt(p)
        str_Sxq = fmt(S_xq)
        str_Stt = fmt(S_thuc_te)
        str_gia = f"{don_gia:,}".replace(',', ' ')
        str_cp = f"{chi_phi:,}".replace(',', ' ')
        
        noidungcauhoi = ('''Một nhà máy cơ khí chế tạo một chiếc phễu công nghiệp bằng inox có dạng hình chóp tứ giác đều đặt ngược (đỉnh quay xuống dưới, miệng phễu hình vuông ở trên không nắp). Miệng phễu có cạnh dài $%s\\text{ m}$ và chiều sâu của phễu (chiều cao hình chóp) là $%s\\text{ m}$.\\
a) Tính thể tích nguyên liệu tối đa mà phễu có thể chứa được.\\
b) Biết giá gia công inox là $%s\\text{ đồng/m}^2$ và phần diện tích hao hụt khi cắt ghép chiếm $%s\\%%$ diện tích bề mặt xung quanh của phễu. Tính tổng chi phí làm chiếc phễu đó.
\\begin{center}
\\begin{tikzpicture}[scale=0.95, font=\\footnotesize, line join=round, line cap=round, >=stealth]
\\coordinate (A) at (0,0);
\\coordinate (B) at (-1.5,-1.2);
\\coordinate (C) at (2.8,-1.2);
\\coordinate (D) at (4.3,0);
\\coordinate (O) at ($(A)!0.5!(C)$);
\\coordinate (S) at ($(O)+(0,-3.2)$);
\\coordinate (H) at ($(C)!0.5!(D)$);
\\draw[line width=1pt] (A)--(B)--(C)--(D)--cycle (S)--(B) (S)--(C) (S)--(D) (S)--(H);
\\draw[line width=1pt, dashed] (S)--(A) (A)--(C) (B)--(D) (S)--(O) (O)--(H);
\\fill (A) circle (1pt) node[above left] {$A$};
\\fill (B) circle (1pt) node[below left] {$B$};
\\fill (C) circle (1pt) node[below right] {$C$};
\\fill (D) circle (1pt) node[right] {$D$};
\\fill (O) circle (1pt) node[above] {$O$};
\\fill (S) circle (1pt) node[below] {$S$};
\\fill (H) circle (1pt) node[right] {$H$};
\\end{tikzpicture}
\\end{center}'''
                         % (str_a, str_h, str_gia, hao_hut))
        
        loigiai = ('''\\begin{enumEX}[a)]{1}
\\item Diện tích miệng phễu hình vuông là:\\
$S = %s^2 = %s\\text{ (m}^2\\text{)}$.\\
Thể tích nguyên liệu tối đa mà phễu có thể chứa được là:\\
$V = \\dfrac{1}{3} S \\cdot h = \\dfrac{1}{3} \\cdot %s \\cdot %s = %s\\text{ (m}^3\\text{)}$.
\\item Gọi $O$ là tâm của miệng phễu $ABCD$ và $H$ là trung điểm của cạnh $CD$. Ta có chiều cao $SO = %s\\text{ m}$ và $OH = \\dfrac{%s}{2} = %s\\text{ (m)}$.\\
- Áp dụng định lí Pythagore cho tam giác $SOH$ vuông tại $O$, trung đoạn $d = SH$ của phễu là:\\
$d = \\sqrt{SO^2 + OH^2} = \\sqrt{%s^2 + %s^2} = \\sqrt{%s} = %s\\text{ (m)}$.\\
- Nửa chu vi miệng phễu là $p = \\dfrac{4 \\cdot %s}{2} = %s\\text{ (m)}$.\\
- Diện tích bề mặt xung quanh của chiếc phễu là:\\
$S_{xq} = p \\cdot d = %s \\cdot %s = %s\\text{ (m}^2\\text{)}$.\\
- Do phần diện tích hao hụt chiếm $%s\\%%$ diện tích xung quanh nên diện tích inox thực tế cần dùng là:\\
$S_{\\text{thực tế}} = %s \\cdot (100\\%% + %s\\%%) = %s \\cdot %s = %s\\text{ (m}^2\\text{)}$.\\
- Tổng chi phí làm chiếc phễu đó là:\\
$%s \\cdot %s = %s\\text{ (đồng)}$.
\\end{enumEX}'''
                   % (str_a, str_Sday, str_Sday, str_h, str_V, str_h, str_a, str_half_a, str_h, str_half_a, fmt(d**2), str_d, str_a, str_p, str_p, str_d, str_Sxq, hao_hut, str_Sxq, hao_hut, str_Sxq, fmt(Decimal(100+hao_hut)/Decimal(100)), str_Stt, str_Stt, str_gia, str_cp))

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n\\loigiai{\n' +
               str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
