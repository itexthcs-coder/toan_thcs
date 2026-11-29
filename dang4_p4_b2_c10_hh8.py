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

# Dạng 4: Tìm cạnh đáy và diện tích toàn phần từ thể tích và tỉ số chiều cao/cạnh đáy
def bt_dang4_p4_b2_c10_hh8(self):
    lisdang = ['1']
    dang = random.choice(lisdang)
    
    if dang == '1':
        # Chọn a chẵn để h = 1.5 * a nguyên => V = 1/3 * a^2 * 1.5a = 0.5 * a^3 nguyên
        a = random.choice([4, 6, 8, 10, 12])
        h = Rational(3, 2) * a
        h_int = int(h)
        V = (a**3) // 2
        S_day = a**2
        half_a = a // 2
        d_sq = h_int**2 + half_a**2
        # Làm tròn d và S_tp bằng Decimal
        d_val = Decimal(str(math.sqrt(d_sq))).quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)
        S_xq_val = Decimal(str(2 * a * math.sqrt(d_sq))).quantize(Decimal('0.1'), rounding=ROUND_HALF_UP)
        S_tp_val = (Decimal(str(S_day)) + Decimal(str(2 * a * math.sqrt(d_sq)))).quantize(Decimal('0.1'), rounding=ROUND_HALF_UP)
        
        str_d = str(d_val).replace('.', ',')
        str_Stp = str(S_tp_val).replace('.', ',')
        
        noidungcauhoi = ('''Một hình chóp tứ giác đều có thể tích bằng $%s\\text{ cm}^3$. Biết chiều cao của hình chóp gấp $1,5$ lần độ dài cạnh đáy. Tính độ dài cạnh đáy và diện tích toàn phần của hình chóp (làm tròn kết quả diện tích toàn phần đến chữ số thập phân thứ nhất).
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
                         % (V))
        
        loigiai = ('''Gọi độ dài cạnh đáy của hình chóp tứ giác đều là $a\\text{ (cm)}$ ($a > 0$).\\
Vì chiều cao của hình chóp gấp $1,5$ lần độ dài cạnh đáy nên chiều cao của hình chóp là $h = 1,5a\\text{ (cm)}$.\\
- Diện tích mặt đáy của hình chóp là $S = a^2\\text{ (cm}^2\\text{)}$.\\
- Thể tích của hình chóp tứ giác đều là:\\
$V = \\dfrac{1}{3} S \\cdot h = \\dfrac{1}{3} \\cdot a^2 \\cdot 1,5a = 0,5a^3\\text{ (cm}^3\\text{)}$.\\
- Theo đề bài, ta có $0,5a^3 = %s \\Rightarrow a^3 = %s \\Rightarrow a = %s\\text{ (cm)}$.\\
- Khi đó chiều cao của hình chóp là $h = 1,5 \\cdot %s = %s\\text{ (cm)}$ và nửa cạnh đáy là $OH = \\dfrac{%s}{2} = %s\\text{ (cm)}$.\\
- Áp dụng định lí Pythagore cho tam giác vuông $SOH$, ta tính được trung đoạn $d = SH$ là:\\
$d = \\sqrt{h^2 + OH^2} = \\sqrt{%s^2 + %s^2} = \\sqrt{%s} \\approx %s\\text{ (cm)}$.\\
- Nửa chu vi đáy là $p = 2a = 2 \\cdot %s = %s\\text{ (cm)}$.\\
- Diện tích xung quanh của hình chóp là:\\
$S_{xq} = p \\cdot d = %s \\cdot \\sqrt{%s}\\text{ (cm}^2\\text{)}$.\\
- Diện tích mặt đáy là $S_{\\text{đáy}} = %s^2 = %s\\text{ (cm}^2\\text{)}$.\\
- Diện tích toàn phần của hình chóp là:\\
$S_{tp} = S_{xq} + S_{\\text{đáy}} = %s\\sqrt{%s} + %s \\approx %s\\text{ (cm}^2\\text{)}$.\\
Vậy độ dài cạnh đáy là $%s\\text{ cm}$ và diện tích toàn phần của hình chóp khoảng $%s\\text{ cm}^2$.'''
                   % (V, 2*V, a, a, h_int, a, half_a, h_int, half_a, d_sq, str_d, a, 2*a, 2*a, d_sq, a, S_day, 2*a, d_sq, S_day, str_Stp, a, str_Stp))

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n\\loigiai{\n' +
               str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
