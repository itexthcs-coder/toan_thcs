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

def bt_dang20_p3_b1_c5_hh6(self):
    # Dạng 20: Bài toán thực tế tính chi phí quy hoạch bồn hoa công viên đối xứng trục (TikZ)
    # Bon hoa hcn a x b (m), noi trung diem 4 canh tao hinh thoi o giua trong hoa hong (dt = S/2), 4 goc trong co (dt = S/2).
    # Gia hoa p1 nghin/m^2, gia co p2 nghin/m^2 -> chi phi = S/2 * (p1 + p2) nghin dong = S*(p1+p2)/2000 trieu dong!
    # Chon S, p1, p2 de ket qua tinh theo trieu dong nam trong [1,5..9,75] (<= 4 ky tu)!
    cfg = random.choice([
        (10, 6, 120, 80),   # S=60, S/2=30 -> 30*200 = 6000 nghin = 6 trieu -> chon so le hon
        (12, 5, 110, 70),   # S=60, S/2=30 -> 30*180 = 5400 nghin = 5,4 trieu
        (10, 5, 150, 90),   # S=50, S/2=25 -> 25*240 = 6000 nghin
        (10, 7, 130, 70),   # S=70, S/2=35 -> 35*200 = 7000
        (12, 6, 120, 60),   # S=72, S/2=36 -> 36*180 = 6480 nghin = 6,48 trieu!
        (10, 8, 110, 50),   # S=80, S/2=40 -> 40*160 = 6400 nghin = 6,4 trieu
        (14, 5, 130, 90),   # S=70, S/2=35 -> 35*220 = 7700 nghin = 7,7 trieu
        (15, 6, 140, 60),   # S=90, S/2=45 -> 45*200 = 9000 nghin = 9 trieu
        (11, 6, 150, 100),  # S=66, S/2=33 -> 33*250 = 8250 nghin = 8,25 trieu
        (12, 4, 160, 90),   # S=48, S/2=24 -> 24*250 = 6000 nghin
        (14, 6, 130, 70),   # S=84, S/2=42 -> 42*200 = 8400 nghin = 8,4 trieu
        (10, 9, 120, 80),   # S=90, S/2=45 -> 45*200 = 9000 nghin = 9 trieu
        (15, 4, 170, 80),   # S=60, S/2=30 -> 30*250 = 7500 nghin = 7,5 trieu
        (10, 5, 140, 50),   # S=50, S/2=25 -> 25*190 = 4750 nghin = 4,75 trieu
        (10, 6, 110, 40)    # S=60, S/2=30 -> 30*150 = 4500 nghin = 4,5 trieu
    ])
    dai, rong, p1, p2 = cfg
    s_bon = dai * rong
    s_nua = s_bon // 2
    chi_phi_nghin = s_nua * (p1 + p2)
    chi_phi_trieu = Decimal(chi_phi_nghin) / Decimal(1000)

    def fmt(d):
        st = format(d.normalize(), 'f')
        if '.' in st:
            st = st.rstrip('0').rstrip('.')
        return st.replace('.', ',')

    kq_str = fmt(chi_phi_trieu)

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.85, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (A) at (-2.4,1.5);\n'
        '\\coordinate (B) at (2.4,1.5);\n'
        '\\coordinate (C) at (2.4,-1.5);\n'
        '\\coordinate (D) at (-2.4,-1.5);\n'
        '\\coordinate (M) at (0,1.5);\n'
        '\\coordinate (N) at (2.4,0);\n'
        '\\coordinate (P) at (0,-1.5);\n'
        '\\coordinate (Q) at (-2.4,0);\n'
        '\\draw[line width=1pt] (A)--(B)--(C)--(D)--cycle;\n'
        '\\fill[black!18] (M)--(N)--(P)--(Q)--cycle;\n'
        '\\draw[line width=1pt] (M)--(N)--(P)--(Q)--cycle;\n'
        '\\draw[line width=0.8pt, dashed] (M)--(P) (Q)--(N);\n'
        '\\fill (A) circle (1pt) node[above left] {$A$};\n'
        '\\fill (B) circle (1pt) node[above right] {$B$};\n'
        '\\fill (C) circle (1pt) node[below right] {$C$};\n'
        '\\fill (D) circle (1pt) node[below left] {$D$};\n'
        '\\fill (M) circle (1pt) node[above] {$M$};\n'
        '\\fill (N) circle (1pt) node[right] {$N$};\n'
        '\\fill (P) circle (1pt) node[below] {$P$};\n'
        '\\fill (Q) circle (1pt) node[left] {$Q$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    noidungcauhoi = (
        'Một bồn cây công viên hình chữ nhật $ABCD$ có kích thước $%s\\text{ m} \\times %s\\text{ m}$. Người ta nối trung điểm $M, N, P, Q$ của bốn cạnh để tạo khu vực trồng hoa hình thoi ở chính giữa (phần tô xám), bốn tam giác ở bốn góc trồng cỏ (như hình vẽ). Biết chi phí trồng hoa là $%s$ nghìn đồng mỗi mét vuông và chi phí trồng cỏ là $%s$ nghìn đồng mỗi mét vuông. Tổng chi phí trồng hoa và cỏ cho cả bồn cây đó là bao nhiêu triệu đồng?\n%s'
        % (dai, rong, p1, p2, tikz)
    )

    dapan = '\\shortans[0]{$%s$}\n' % (str(kq_str))

    loigiai = (
        'Hai đường thẳng $MP$ và $QN$ là hai trục đối xứng của hình chữ nhật $ABCD$ và đồng thời là hai đường chéo của hình thoi $MNPQ$, với $MP = %s\\text{ m}$ và $QN = %s\\text{ m}$.\\\\'
        'Diện tích hình chữ nhật $ABCD$ là: $%s \\cdot %s = %s\\text{ (m}^2\\text{)}$.\\\\'
        'Diện tích phần trồng hoa hình thoi $MNPQ$ là: $\\dfrac{1}{2} \\cdot %s \\cdot %s = %s\\text{ (m}^2\\text{)}$.\\\\'
        'Diện tích phần trồng cỏ ở bốn góc là: $%s - %s = %s\\text{ (m}^2\\text{)}$.\\\\'
        'Tổng chi phí trồng hoa và cỏ là: $%s \\cdot %s + %s \\cdot %s = %s$ (nghìn đồng) $= %s$ (triệu đồng).\\\\'
        'Vậy đáp án là $%s$.'
        % (rong, dai, dai, rong, s_bon, rong, dai, s_nua, s_bon, s_nua, s_nua, s_nua, p1, s_nua, p2, chi_phi_nghin, kq_str, kq_str)
    )

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + str(dapan) +
               '\\loigiai{ \n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
