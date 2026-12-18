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
#from PyQt5.QtWebEngineWidgets import QWebEngineView
#from PyQt5.QtCore import QUrl
#from sympy import latex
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
# Bổ sung các widget và core cho Splash Screen
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QDialog, QLabel, QLineEdit, 
    QPushButton, QComboBox, QCheckBox, QTextEdit, QVBoxLayout, 
    QHBoxLayout, QGridLayout, QMessageBox, QColorDialog,
    QSplashScreen, QProgressBar  # <-- BỔ SUNG 2 CÁI NÀY
)
from PyQt5.QtCore import Qt, QSettings, QThread, pyqtSignal  # <-- BỔ SUNG QThread, pyqtSignal
from PyQt5.QtGui import QIcon, QPixmap, QFont
from PyQt5.QtGui import QFont, QBrush, QColor
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QSplitter, QTreeWidget, QTreeWidgetItem, QTextEdit, QLabel, 
    QSpacerItem, QSizePolicy, QStackedWidget, QPushButton, QCheckBox, QSpinBox,
    QScrollArea  # <-- Thêm mục này vào đây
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
### CÔNG CỤ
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
from mpl_toolkits.mplot3d import Axes3D  # Cần cho 3D


def fmt_num(val):
    if isinstance(val, Decimal):
        val = float(val)
    if abs(val - round(val)) < 1e-9:
        return str(int(round(val)))
    s = ("%.2f" % val).rstrip('0').rstrip('.')
    return s.replace('.', ',')

def bt_dang20_p1_b2_c10_hh7(self):
    b_rong = random.randint(4, 8)
    a_dai = random.randint(8, 14)
    c_cao = random.randint(6, 10)
    d_nhon = random.randint(3, 6)
    if (b_rong * d_nhon) % 2 != 0:
        b_rong = random.choice([4, 6, 8])
    v_hhcn = a_dai * b_rong * c_cao
    s_tri = (b_rong * d_nhon) // 2
    v_lt = s_tri * c_cao
    v_tot = v_hhcn + v_lt
    nhieu = [v_hhcn, v_hhcn + b_rong * d_nhon * c_cao, v_hhcn - v_lt]
    cand = []
    for x in nhieu:
        if x != v_tot and x > 0 and x not in cand:
            cand.append(x)
    extra = 20
    while len(cand) < 3:
        v = v_tot + extra
        if v not in cand and v != v_tot:
            cand.append(v)
        extra += 20
    s = ['$%s\\text{ cm}^3$' % str(cand[i]) for i in range(3)]
    da = '$%s\\text{ cm}^3$' % str(v_tot)
    opts = ['\\True ' + da] + s
    random.shuffle(opts)

    tikz_code = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.72, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (A) at (0,0);\n'
        '\\coordinate (B) at (3.2,0);\n'
        '\\coordinate (C) at (4.4,0.8);\n'
        '\\coordinate (D) at (1.2,0.8);\n'
        '\\coordinate (P) at (1.6,-0.9);\n'
        '\\coordinate (A1) at (0,2.4);\n'
        '\\coordinate (B1) at (3.2,2.4);\n'
        '\\coordinate (C1) at (4.4,3.2);\n'
        '\\coordinate (D1) at (1.2,3.2);\n'
        '\\coordinate (P1) at (1.6,1.5);\n'
        '\\draw[line width=1pt] (A)--(P)--(B)--(C)--(C1)--(D1)--(A1)--cycle;\n'
        '\\draw[line width=1pt] (A1)--(P1)--(B1)--(C1) (P)--(P1) (B)--(B1);\n'
        '\\draw[line width=1pt, dashed] (A)--(B) (A)--(D) (D)--(C) (D)--(D1);\n'
        '\\node[below right] at (3.8,0.4) {$%s\\text{ cm}$};\n'
        '\\node[below] at (0.8,-0.45) {$%s\\text{ cm}$};\n'
        '\\node[right] at (4.4,2.0) {$%s\\text{ cm}$};\n'
        '\\node[above] at (2.8,3.2) {$%s\\text{ cm}$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    ) % (str(a_dai), str(d_nhon), str(c_cao), str(b_rong))

    noidungcauhoi = (
        '''Cho khối hình học được ghép từ một hình hộp chữ nhật (chiều dài $%s\\text{ cm}$, chiều rộng $%s\\text{ cm}$, chiều cao $%s\\text{ cm}$) và một hình lăng trụ đứng tam giác có chung chiều cao $%s\\text{ cm}$, đáy là tam giác có cạnh bằng $%s\\text{ cm}$ và đường cao ứng với cạnh đó bằng $%s\\text{ cm}$ (minh họa như hình vẽ). Thể tích của khối ghép bằng
%s'''
        % (str(a_dai), str(b_rong), str(c_cao), str(c_cao), str(b_rong), str(d_nhon), tikz_code)
    )
    loigiai = (
        '''Thể tích phần hình hộp chữ nhật là $V_1 = %s \\cdot %s \\cdot %s = %s\\text{ cm}^3$.\\\\
Diện tích đáy tam giác của hình lăng trụ đứng là $S_{\\text{đáy}} = \\dfrac{1}{2} \\cdot %s \\cdot %s = %s\\text{ cm}^2$.\\\\
Thể tích phần hình lăng trụ đứng tam giác là $V_2 = %s \\cdot %s = %s\\text{ cm}^3$.\\\\
Vậy thể tích khối ghép bằng $V_1 + V_2 = %s + %s = %s\\text{ cm}^3$.'''
        % (str(a_dai), str(b_rong), str(c_cao), str(v_hhcn), str(b_rong), str(d_nhon), str(s_tri), str(s_tri), str(c_cao), str(v_lt), str(v_hhcn), str(v_lt), str(v_tot))
    )
    content = (
        '\\begin{minipage}{\\textwidth} \n' +
        '\\begin{ex}\n' +
        str(noidungcauhoi) + '\n\\choice \n' +
        '{' + str(opts[0]) + '}\n' +
        '{' + str(opts[1]) + '}\n' +
        '{' + str(opts[2]) + '}\n' +
        '{' + str(opts[3]) + '}\n' +
        '\\loigiai{' + str(loigiai) + '}\n' +
        '\\end{ex}\n \\end{minipage} \n\n'
    )
    return content
