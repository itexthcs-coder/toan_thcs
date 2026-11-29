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

# Dạng 11: Tính độ dài cạnh bên và thể tích khi biết chu vi đáy và diện tích một mặt bên
def bt_dang11_p4_b2_c10_hh8(self):
    lisdang = ['1']
    dang = random.choice(lisdang)
    
    if dang == '1':
        # Chọn half_a và h sao cho d nguyên => S_mat_ben = 1/2 * a * d = half_a * d nguyên
        configs = [
            (6, 8, 10),
            (5, 12, 13),
            (8, 15, 17),
            (7, 24, 25),
            (12, 5, 13),
            (12, 9, 15)
        ]
        half_a, h, d = random.choice(configs)
        a = 2 * half_a
        C_day = 4 * a
        S_mb = half_a * d
        b_sq = d**2 + half_a**2
        S_day = a**2
        V = Rational(S_day * h, 3)
        str_V = str(V) if V.q == 1 else '\\dfrac{%s}{%s}' % (V.p, V.q)
        
        # Rút gọn căn bậc hai của b_sq bằng sympy
        b_sym = sqrt(b_sq)
        str_b = latex(b_sym)
        
        noidungcauhoi = ('''Cho hình chóp tứ giác đều $S.ABCD$ có chu vi đáy bằng $%s\\text{ cm}$ và diện tích một mặt bên bằng $%s\\text{ cm}^2$. Tính độ dài cạnh bên $SA$ và thể tích của hình chóp $S.ABCD$.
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
                         % (C_day, S_mb))
        
        loigiai = ('''- Vì đáy $ABCD$ là hình vuông có chu vi bằng $%s\\text{ cm}$ nên độ dài cạnh đáy của hình chóp là:\\
$a = \\dfrac{%s}{4} = %s\\text{ (cm)}$.\\
- Gọi $H$ là trung điểm của cạnh $CD$, ta có $SH$ là trung đoạn của hình chóp và $HC = \\dfrac{CD}{2} = \\dfrac{%s}{2} = %s\\text{ (cm)}$.\\
- Diện tích mặt bên $SCD$ bằng $%s\\text{ cm}^2$ nên ta có:\\
$\\dfrac{1}{2} \\cdot SH \\cdot CD = %s \\Rightarrow SH = \\dfrac{2 \\cdot %s}{%s} = %s\\text{ (cm)}$.\\
- Xét tam giác $SHC$ vuông tại $H$, áp dụng định lí Pythagore ta có:\\
$SC^2 = SH^2 + HC^2 = %s^2 + %s^2 = %s + %s = %s$.\\
Do tất cả các cạnh bên của hình chóp tứ giác đều bằng nhau nên độ dài cạnh bên $SA = SC = \\sqrt{%s} = %s\\text{ (cm)}$.\\
- Gọi $O$ là tâm hình vuông đáy $ABCD$, ta có $OH = %s\\text{ cm}$. Xét tam giác $SOH$ vuông tại $O$, chiều cao $SO$ của hình chóp là:\\
$SO = \\sqrt{SH^2 - OH^2} = \\sqrt{%s^2 - %s^2} = \\sqrt{%s - %s} = \\sqrt{%s} = %s\\text{ (cm)}$.\\
- Diện tích mặt đáy $ABCD$ là $S = %s^2 = %s\\text{ (cm}^2\\text{)}$.\\
- Thể tích của hình chóp tứ giác đều $S.ABCD$ là:\\
$V = \\dfrac{1}{3} S \\cdot SO = \\dfrac{1}{3} \\cdot %s \\cdot %s = %s\\text{ (cm}^3\\text{)}$.\\
Vậy độ dài cạnh bên $SA = %s\\text{ cm}$ và thể tích của hình chóp là $%s\\text{ cm}^3$.'''
                   % (C_day, C_day, a, a, half_a, S_mb, S_mb, S_mb, a, d, d, half_a, d**2, half_a**2, b_sq, b_sq, str_b, half_a, d, half_a, d**2, half_a**2, h**2, h, a, S_day, S_day, h, str_V, str_b, str_V))

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n\\loigiai{\n' +
               str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
