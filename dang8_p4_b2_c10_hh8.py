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

# Dạng 8: Tính diện tích bề mặt và thể tích khối ghép bởi hai hình chóp chung đáy
def bt_dang8_p4_b2_c10_hh8(self):
    lisdang = ['1']
    dang = random.choice(lisdang)
    
    if dang == '1':
        # Chọn nửa cạnh đáy half_a sao cho cả h1 và h2 đều cho trung đoạn d1, d2 nguyên
        # Ví dụ half_a = 6 => (8, 6, 10) và (6, 8, 10) hoặc half_a = 12 => (5, 12, 13) và (9, 12, 15) và (16, 12, 20)
        configs = [
            (12, 5, 13, 9, 15),
            (12, 5, 13, 16, 20),
            (12, 9, 15, 16, 20),
            (6, 8, 10, 8, 10)
        ]
        # Để h1 != h2, loại (6,8,10,8,10) và dùng thêm half_a = 15: (8, 15, 17) và (20, 15, 25)
        configs = [
            (12, 5, 13, 9, 15),
            (12, 5, 13, 16, 20),
            (12, 9, 15, 16, 20),
            (15, 8, 17, 20, 25)
        ]
        half_a, h1, d1, h2, d2 = random.choice(configs)
        a = 2 * half_a
        p = 2 * a
        S_xq1 = p * d1
        S_xq2 = p * d2
        S_be_mat = S_xq1 + S_xq2
        S_day = a * a
        V1 = (S_day * h1) // 3
        V2 = (S_day * h2) // 3
        V_tong = V1 + V2
        
        noidungcauhoi = ('''Người ta ghép khít mặt đáy của hai hình chóp tứ giác đều $S_1.ABCD$ và $S_2.ABCD$ có cùng cạnh đáy bằng $%s\\text{ cm}$ để tạo thành một khối đa diện $8$ mặt như hình vẽ. Biết chiều cao của hai hình chóp thành phần lần lượt là $%s\\text{ cm}$ và $%s\\text{ cm}$. Tính tổng diện tích bề mặt bên ngoài và tổng thể tích của khối đa diện đó.
\\begin{center}
\\begin{tikzpicture}[scale=0.9, font=\\footnotesize, line join=round, line cap=round, >=stealth]
\\coordinate (A) at (0,0);
\\coordinate (B) at (-1.5,-1.2);
\\coordinate (C) at (2.8,-1.2);
\\coordinate (D) at (4.3,0);
\\coordinate (O) at ($(A)!0.5!(C)$);
\\coordinate (S1) at ($(O)+(0,2.8)$);
\\coordinate (S2) at ($(O)+(0,-2.8)$);
\\draw[line width=1pt] (S1)--(B)--(C)--(D)--cycle (S1)--(C) (S2)--(B)--(C)--(D)--cycle (S2)--(C);
\\draw[line width=1pt, dashed] (B)--(A)--(D) (A)--(C) (B)--(D) (S1)--(A) (S2)--(A) (S1)--(S2);
\\fill (A) circle (1pt) node[left] {$A$};
\\fill (B) circle (1pt) node[below left] {$B$};
\\fill (C) circle (1pt) node[below right] {$C$};
\\fill (D) circle (1pt) node[right] {$D$};
\\fill (O) circle (1pt) node[right] {$O$};
\\fill (S1) circle (1pt) node[above] {$S_1$};
\\fill (S2) circle (1pt) node[below] {$S_2$};
\\end{tikzpicture}
\\end{center}'''
                         % (a, h1, h2))
        
        loigiai = ('''Gọi $O$ là tâm của hình vuông chung $ABCD$ và $H$ là trung điểm của cạnh $CD$. Ta có nửa cạnh đáy là $OH = \\dfrac{%s}{2} = %s\\text{ (cm)}$ và nửa chu vi đáy chung là $p = \\dfrac{4 \\cdot %s}{2} = %s\\text{ (cm)}$.\\
- Tính trung đoạn $d_1$ và diện tích xung quanh của hình chóp thứ nhất ($h_1 = %s\\text{ cm}$):\\
Áp dụng định lí Pythagore, ta có $d_1 = \\sqrt{h_1^2 + OH^2} = \\sqrt{%s^2 + %s^2} = \\sqrt{%s} = %s\\text{ (cm)}$.\\
Diện tích xung quanh của hình chóp thứ nhất là: $S_{xq1} = p \\cdot d_1 = %s \\cdot %s = %s\\text{ (cm}^2\\text{)}$.\\
- Tính trung đoạn $d_2$ và diện tích xung quanh của hình chóp thứ hai ($h_2 = %s\\text{ cm}$):\\
Áp dụng định lí Pythagore, ta có $d_2 = \\sqrt{h_2^2 + OH^2} = \\sqrt{%s^2 + %s^2} = \\sqrt{%s} = %s\\text{ (cm)}$.\\
Diện tích xung quanh của hình chóp thứ hai là: $S_{xq2} = p \\cdot d_2 = %s \\cdot %s = %s\\text{ (cm}^2\\text{)}$.\\
- Vì mặt đáy chung bị che khuất bên trong nên tổng diện tích bề mặt bên ngoài của khối đa diện là:\\
$S = S_{xq1} + S_{xq2} = %s + %s = %s\\text{ (cm}^2\\text{)}$.\\
- Diện tích mặt đáy chung là $S_{\\text{đáy}} = %s^2 = %s\\text{ (cm}^2\\text{)}$.\\
- Tổng thể tích của khối đa diện là:\\
$V = V_1 + V_2 = \\dfrac{1}{3} S_{\\text{đáy}} \\cdot h_1 + \\dfrac{1}{3} S_{\\text{đáy}} \\cdot h_2 = \\dfrac{1}{3} \\cdot %s \\cdot (%s + %s) = %s\\text{ (cm}^3\\text{)}$.\\
Vậy tổng diện tích bề mặt bên ngoài bằng $%s\\text{ cm}^2$ và tổng thể tích bằng $%s\\text{ cm}^3$.'''
                   % (a, half_a, a, p, h1, h1, half_a, d1**2, d1, p, d1, S_xq1, h2, h2, half_a, d2**2, d2, p, d2, S_xq2, S_xq1, S_xq2, S_be_mat, a, S_day, S_day, h1, h2, V_tong, S_be_mat, V_tong))

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n\\loigiai{\n' +
               str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
