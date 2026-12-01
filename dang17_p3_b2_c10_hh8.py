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

from sympy.abc import x, y, z, t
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
import time
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QDialog, QLabel, QLineEdit, 
    QPushButton, QComboBox, QCheckBox, QTextEdit, QVBoxLayout, 
    QHBoxLayout, QGridLayout, QMessageBox, QColorDialog,
    QSplashScreen, QProgressBar
)
from PyQt5.QtCore import Qt, QSettings, QThread, pyqtSignal
from PyQt5.QtGui import QIcon, QPixmap, QFont, QBrush, QColor
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QSplitter, QTreeWidget, QTreeWidgetItem, QTextEdit, QLabel, 
    QSpacerItem, QSizePolicy, QStackedWidget, QPushButton, QCheckBox, QSpinBox,
    QScrollArea
)
from PyQt5.QtGui import QPainter, QColor, QPen
from PyQt5.QtCore import Qt, QPropertyAnimation, pyqtProperty
from functools import wraps
from nacl.signing import VerifyKey
from nacl.encoding import HexEncoder
from nacl.exceptions import BadSignatureError
import numpy as np
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QPushButton, QDialog, 
    QVBoxLayout, QHBoxLayout, QTabWidget, QWidget, 
    QLabel, QSlider, QDoubleSpinBox, QGroupBox
)
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure
from mpl_toolkits.mplot3d import Axes3D

def bt_dang17_p3_b2_c10_hh8(self):
    # Dạng 17 (Thực tế 2): Tháp đồng hồ ghép hình hộp chữ nhật và hình chóp tứ giác đều - tính diện tích sơn
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        bo_so = [(6, 4, 5), (8, 3, 5), (10, 12, 13), (12, 8, 10)]
        a, h_chop, d = random.choice(bo_so)
        h_than = random.choice([10, 12, 15, 18, 20])
        s_than = 4 * a * h_than
        s_mai = 2 * a * d
        s_tong = s_than + s_mai
        kq_str = str(s_tong)

        noidungcauhoi = ('''Một tháp đồng hồ kỷ niệm tại quảng trường có phần thân dưới dạng hình hộp chữ nhật cao $%s\\text{ m}$, đáy là hình vuông cạnh $%s\\text{ m}$; phần mái chóp phía trên dạng hình chóp tứ giác đều cao $%s\\text{ m}$ (đáy mái trùng khít với mặt trên của thân tháp). Người ta dự định sơn phủ chống thấm toàn bộ mặt ngoài phần thân tháp và phần mái chóp (không sơn đáy tiếp đất). Tính tổng diện tích bề mặt cần sơn (đơn vị: $\\text{m}^2$).'''
                         % (h_than, a, h_chop))

        dapan = '\\shortans[0]{$%s$}\n' % (str(kq_str))

        loigiai = ('''
\\begin{center}
\\begin{tikzpicture}[scale=0.8, font=\\footnotesize, line join=round, line cap=round, >=stealth]
\\coordinate (A) at (0,0);
\\coordinate (B) at (-1.2,-1.1);
\\coordinate (C) at (2.4,-1.1);
\\coordinate (D) at (3.6,0);
\\coordinate (A1) at (0,2.2);
\\coordinate (B1) at (-1.2,1.1);
\\coordinate (C1) at (2.4,1.1);
\\coordinate (D1) at (3.6,2.2);
\\coordinate (O1) at ($(A1)!0.5!(C1)$);
\\coordinate (S) at ($(O1)+(0,2.2)$);
\\coordinate (H1) at ($(C1)!0.5!(D1)$);
\\draw[line width=1pt] (B)--(C)--(D) (B)--(B1) (C)--(C1) (D)--(D1) (B1)--(C1)--(D1) (S)--(B1) (S)--(C1) (S)--(D1) (S)--(H1);
\\draw[line width=1pt, dashed] (A)--(B) (A)--(D) (A)--(A1) (A1)--(B1) (A1)--(D1) (S)--(A1) (S)--(O1) (O1)--(H1);
\\fill (A) circle (1pt) (B) circle (1pt) (C) circle (1pt) (D) circle (1pt);
\\fill (A1) circle (1pt) (B1) circle (1pt) (C1) circle (1pt) (D1) circle (1pt);
\\fill (O1) circle (1pt) (S) circle (1pt) node[above] {$S$};
\\end{tikzpicture}
\\end{center}

\\begin{center}
\\begin{tabular}{|l|c|}
\\hline
\\textbf{Bộ phận tháp} & \\textbf{Công thức diện tích xung quanh} \\\\
\\hline
Thân tháp (hình hộp chữ nhật) & $S_1 = 4 \\cdot a \\cdot h_{\\text{thân}}$ \\\\
\\hline
Mái chóp (hình chóp tứ giác đều) & $S_2 = 2 \\cdot a \\cdot d$ \\\\
\\hline
\\end{tabular}
\\end{center}
Diện tích bốn mặt xung quanh của phần thân tháp là:\\\\
$S_1 = 4 \\cdot %s \\cdot %s = %s\\text{ (m}^2\\text{)}$.\\\\
Độ dài trung đoạn của phần mái chóp là:\\\\
$d = \\sqrt{%s^2 + \\left(\\dfrac{%s}{2}\\right)^2} = \\sqrt{%s + %s} = %s\\text{ (m)}$.\\\\
Diện tích xung quanh của phần mái chóp là:\\\\
$S_2 = (2 \\cdot %s) \\cdot %s = %s\\text{ (m}^2\\text{)}$.\\\\
Tổng diện tích bề mặt cần sơn là: $S = S_1 + S_2 = %s + %s = %s\\text{ (m}^2\\text{)}$.'''
                   % (a, h_than, s_than, h_chop, a, h_chop**2, (a//2)**2, d, a, d, s_mai, s_than, s_mai, s_tong))

    # Xuất câu trắc nghiệm
    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + str(dapan) +
               '\\loigiai{\n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
