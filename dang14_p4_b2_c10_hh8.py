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

# Dạng 14: Tính chiều cao và thể tích khi biết tổng độ dài tất cả các cạnh và hiệu cạnh bên - cạnh đáy
def bt_dang14_p4_b2_c10_hh8(self):
    lisdang = ['1']
    dang = random.choice(lisdang)
    
    if dang == '1':
        # Hình chóp tứ giác đều có 4 cạnh đáy (a) và 4 cạnh bên (b) => Tổng 8 cạnh = 4a + 4b = 4(a + b)
        a = random.choice([6, 8, 10, 12])
        hieu = random.choice([3, 4, 5, 6, 7])
        b = a + hieu
        tong_canh = 4 * (a + b)
        half_a = a // 2
        d_sq = b**2 - half_a**2
        h_sq = d_sq - half_a**2
        S_day = a**2
        
        h_val = Decimal(str(math.sqrt(h_sq))).quantize(Decimal('0.1'), rounding=ROUND_HALF_UP)
        V_val = Decimal(str(S_day * math.sqrt(h_sq) / 3)).quantize(Decimal('0.1'), rounding=ROUND_HALF_UP)
        str_h = str(h_val).replace('.', ',')
        str_V = str(V_val).replace('.', ',')
        
        noidungcauhoi = ('''Cho hình chóp tứ giác đều $S.ABCD$ có tổng độ dài tất cả các cạnh (gồm các cạnh đáy và các cạnh bên) bằng $%s\\text{ cm}$. Biết độ dài cạnh bên hơn độ dài cạnh đáy là $%s\\text{ cm}$. Tính chiều cao và thể tích của hình chóp (làm tròn kết quả đến hàng phần mười).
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
                         % (tong_canh, hieu))
        
        loigiai = ('''- Hình chóp tứ giác đều $S.ABCD$ có $4$ cạnh đáy bằng nhau (độ dài $a$) và $4$ cạnh bên bằng nhau (độ dài $b$).\\
- Theo đề bài, tổng độ dài tất cả $8$ cạnh bằng $%s\\text{ cm}$ nên ta có:\\
$4a + 4b = %s \\Rightarrow a + b = \\dfrac{%s}{4} = %s\\text{ (cm)}$.\\
- Lại có độ dài cạnh bên hơn độ dài cạnh đáy là $%s\\text{ cm}$ nên $b - a = %s$.\\
- Từ đó ta tính được:\\
Độ dài cạnh bên: $b = \\dfrac{%s + %s}{2} = %s\\text{ (cm)}$.\\
Độ dài cạnh đáy: $a = %s - %s = %s\\text{ (cm)}$.\\
- Gọi $H$ là trung điểm của cạnh $CD$, ta có $HC = \\dfrac{a}{2} = \\dfrac{%s}{2} = %s\\text{ (cm)}$. Áp dụng định lí Pythagore cho tam giác $SHC$ vuông tại $H$, trung đoạn $d = SH$ thỏa mãn:\\
$d^2 = SC^2 - HC^2 = %s^2 - %s^2 = %s - %s = %s$.\\
- Gọi $O$ là tâm đáy $ABCD$, ta có $OH = %s\\text{ cm}$. Áp dụng định lí Pythagore cho tam giác $SOH$ vuông tại $O$, chiều cao $h = SO$ của hình chóp là:\\
$h = \\sqrt{d^2 - OH^2} = \\sqrt{%s - %s^2} = \\sqrt{%s - %s} = \\sqrt{%s} \\approx %s\\text{ (cm)}$.\\
- Diện tích mặt đáy của hình chóp là $S = %s^2 = %s\\text{ (cm}^2\\text{)}$.\\
- Thể tích của hình chóp tứ giác đều $S.ABCD$ là:\\
$V = \\dfrac{1}{3} S \\cdot h = \\dfrac{1}{3} \\cdot %s \\cdot \\sqrt{%s} \\approx %s\\text{ (cm}^3\\text{)}$.\\
Vậy chiều cao của hình chóp khoảng $%s\\text{ cm}$ và thể tích của hình chóp khoảng $%s\\text{ cm}^3$.'''
                   % (tong_canh, tong_canh, tong_canh, a+b, hieu, hieu, a+b, hieu, b, b, hieu, a, a, half_a, b, half_a, b**2, half_a**2, d_sq, half_a, d_sq, half_a, d_sq, half_a**2, h_sq, str_h, a, S_day, S_day, h_sq, str_V, str_h, str_V))

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n\\loigiai{\n' +
               str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
