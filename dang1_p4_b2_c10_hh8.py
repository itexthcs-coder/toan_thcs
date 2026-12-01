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

# Dạng 1: Tính trung đoạn và chiều cao của hình chóp tứ giác đều khi biết diện tích toàn phần và diện tích đáy
def bt_dang1_p4_b2_c10_hh8(self):
    lisdang = ['1']
    dang = random.choice(lisdang)
    
    if dang == '1':
        # Bộ ba Pythagore (h, a/2, d) = (k*u, k*v, k*w) với v = a/2 => a = 2*k*v
        bo_ba = [(4, 3, 5), (12, 5, 13), (8, 6, 10), (15, 8, 17), (24, 7, 25)]
        h_0, half_a_0, d_0 = random.choice(bo_ba)
        k = random.choice([1, 2])
        h = h_0 * k
        half_a = half_a_0 * k
        a = 2 * half_a
        d = d_0 * k
        
        S_day = a * a
        p = 2 * a
        S_xq = p * d
        S_tp = S_xq + S_day
        
        noidungcauhoi = ('''Cho hình chóp tứ giác đều $S.ABCD$ có diện tích toàn phần bằng $%s\\text{ cm}^2$ và diện tích mặt đáy bằng $%s\\text{ cm}^2$. Tính độ dài trung đoạn và chiều cao của hình chóp đó.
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
                         % (S_tp, S_day))
        
        loigiai = ('''Ta tóm tắt các đại lượng của hình chóp tứ giác đều $S.ABCD$ như sau:\\\\
\\begin{center}
\\begin{tabular}{|c|c|c|}
\\hline
\\textbf{Đại lượng} & \\textbf{Kí hiệu} & \\textbf{Giá trị} \\\\
\\hline
Diện tích mặt đáy & $S_{\\text{đáy}}$ & $%s\\text{ cm}^2$ \\\\
\\hline
Diện tích toàn phần & $S_{tp}$ & $%s\\text{ cm}^2$ \\\\
\\hline
\\end{tabular}
\\end{center}
- Diện tích xung quanh của hình chóp tứ giác đều $S.ABCD$ là:\\\\
$S_{xq} = S_{tp} - S_{\\text{đáy}} = %s - %s = %s\\text{ (cm}^2\\text{)}$.\\\\
- Vì đáy $ABCD$ là hình vuông có diện tích bằng $%s\\text{ cm}^2$ nên độ dài cạnh đáy của hình chóp là:\\\\
$a = \\sqrt{%s} = %s\\text{ (cm)}$.\\\\
- Nửa chu vi đáy của hình chóp là:\\\\
$p = \\dfrac{4 \\cdot %s}{2} = %s\\text{ (cm)}$.\\\\
- Từ công thức $S_{xq} = p \\cdot d$, ta suy ra độ dài trung đoạn $SH$ của hình chóp là:\\\\
$d = \\dfrac{S_{xq}}{p} = \\dfrac{%s}{%s} = %s\\text{ (cm)}$.\\\\
- Gọi $O$ là giao điểm hai đường chéo của hình vuông $ABCD$ và $H$ là trung điểm của cạnh $CD$. Ta có $SO$ là chiều cao của hình chóp, $SH = %s\\text{ cm}$ là trung đoạn và $OH = \\dfrac{a}{2} = \\dfrac{%s}{2} = %s\\text{ (cm)}$.\\\\
- Áp dụng định lí Pythagore cho tam giác $SOH$ vuông tại $O$, ta có:\\\\
$SO^2 + OH^2 = SH^2 \\Rightarrow SO^2 = SH^2 - OH^2 = %s^2 - %s^2 = %s - %s = %s$.\\\\
Suy ra chiều cao của hình chóp là $SO = \\sqrt{%s} = %s\\text{ (cm)}$.\\\\
Vậy độ dài trung đoạn của hình chóp là $%s\\text{ cm}$ và chiều cao của hình chóp là $%s\\text{ cm}$.'''
                   % (S_day, S_tp, S_tp, S_day, S_xq, S_day, S_day, a, a, p, S_xq, p, d, d, a, half_a, d, half_a, d**2, half_a**2, h**2, h**2, h, d, h))

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n\\loigiai{\n' +
               str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
