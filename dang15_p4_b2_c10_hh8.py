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

# Dạng 15: Tính trung đoạn, cạnh bên và thể tích khi biết tỉ số diện tích xung quanh và diện tích đáy
def bt_dang15_p4_b2_c10_hh8(self):
    lisdang = ['1']
    dang = random.choice(lisdang)
    
    if dang == '1':
        # S_xq = k * S_day => 2*a*d = k * a^2 => d = (k/2)*a
        # Chọn k chẵn (k = 2, 4) và a chẵn để d nguyên
        k = random.choice([2, 4])
        a = random.choice([6, 8, 10, 12])
        d = (k * a) // 2
        half_a = a // 2
        b_sq = d**2 + half_a**2
        h_sq = d**2 - half_a**2
        S_day = a**2
        
        str_b = latex(sqrt(b_sq))
        str_h = latex(sqrt(h_sq))
        V_sym = Rational(S_day, 3) * sqrt(h_sq)
        str_V = latex(V_sym)
        
        noidungcauhoi = ('''Cho hình chóp tứ giác đều $S.ABCD$ có diện tích xung quanh gấp $%s$ lần diện tích mặt đáy. Biết độ dài cạnh đáy bằng $%s\\text{ cm}$. Tính độ dài trung đoạn, độ dài cạnh bên và thể tích của hình chóp này (giữ kết quả ở dạng căn thức rút gọn).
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
                         % (k, a))
        
        loigiai = ('''- Diện tích mặt đáy hình vuông $ABCD$ là:\\
$S_{\\text{đáy}} = %s^2 = %s\\text{ (cm}^2\\text{)}$.\\
- Vì diện tích xung quanh gấp $%s$ lần diện tích mặt đáy nên:\\
$S_{xq} = %s \\cdot %s = %s\\text{ (cm}^2\\text{)}$.\\
- Nửa chu vi mặt đáy của hình chóp là $p = \\dfrac{4 \\cdot %s}{2} = %s\\text{ (cm)}$.\\
- Từ công thức $S_{xq} = p \\cdot d$, ta suy ra độ dài trung đoạn $SH$ là:\\
$d = \\dfrac{S_{xq}}{p} = \\dfrac{%s}{%s} = %s\\text{ (cm)}$.\\
- Gọi $H$ là trung điểm của cạnh $CD$, ta có $HC = \\dfrac{%s}{2} = %s\\text{ (cm)}$. Áp dụng định lí Pythagore cho tam giác $SHC$ vuông tại $H$, độ dài cạnh bên $SC$ là:\\
$SC = \\sqrt{SH^2 + HC^2} = \\sqrt{%s^2 + %s^2} = \\sqrt{%s + %s} = \\sqrt{%s} = %s\\text{ (cm)}$.\\
- Gọi $O$ là tâm đáy $ABCD$, ta có $OH = %s\\text{ cm}$. Áp dụng định lí Pythagore cho tam giác $SOH$ vuông tại $O$, chiều cao $SO$ của hình chóp là:\\
$SO = \\sqrt{SH^2 - OH^2} = \\sqrt{%s^2 - %s^2} = \\sqrt{%s - %s} = \\sqrt{%s} = %s\\text{ (cm)}$.\\
- Thể tích của hình chóp tứ giác đều $S.ABCD$ là:\\
$V = \\dfrac{1}{3} S_{\\text{đáy}} \\cdot SO = \\dfrac{1}{3} \\cdot %s \\cdot %s = %s\\text{ (cm}^3\\text{)}$.\\
Vậy trung đoạn bằng $%s\\text{ cm}$, cạnh bên bằng $%s\\text{ cm}$ và thể tích bằng $%s\\text{ cm}^3$.'''
                   % (a, S_day, k, k, S_day, k*S_day, a, 2*a, k*S_day, 2*a, d, a, half_a, d, half_a, d**2, half_a**2, b_sq, str_b, half_a, d, half_a, d**2, half_a**2, h_sq, str_h, S_day, str_h, str_V, d, str_b, str_V))

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n\\loigiai{\n' +
               str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
