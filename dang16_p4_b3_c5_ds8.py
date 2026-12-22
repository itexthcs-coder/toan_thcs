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

def bt_dang16_p4_b3_c5_ds8(self):
    # Dạng 16: Phân tích hiệu quả kinh doanh theo quý qua biểu đồ cột kép doanh thu - chi phí
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        while True:
            dt = [
                random.randrange(640, 741, 10),
                random.randrange(580, 671, 10),
                random.randrange(800, 911, 10),
                random.randrange(730, 841, 10),
            ]
            cp = [
                random.randrange(500, dt[0] - 110, 10),
                random.randrange(460, dt[1] - 90, 10),
                random.randrange(580, dt[2] - 180, 10),
                random.randrange(560, dt[3] - 140, 10),
            ]
            ln = [dt[i] - cp[i] for i in range(4)]
            if dt[2] > max(dt[0], dt[1], dt[3]) and ln[2] > max(ln[0], ln[1], ln[3]) and ln[1] < ln[0] and ln[3] < ln[2]:
                break

        exact_ts = Decimal(ln[2] * 100) / Decimal(dt[2])
        ty_suat = exact_ts.quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)
        op_ts = '=' if exact_ts == ty_suat else '\\approx'

        def fmt_vn(d):
            s = str(d)
            if exact_ts == ty_suat and '.' in s:
                s = s.rstrip('0').rstrip('.')
            return s.replace('.', ',')

        y_dt = [round(v / 200.0, 2) for v in dt]
        y_cp = [round(v / 200.0, 2) for v in cp]
        y_top = round(max(y_dt) + 0.5, 2)

        tikz_code = (
            '\\begin{center}\n' +
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n' +
            '\\draw[line width=1pt, ->] (0,0) -- (7.8,0) node[below] {Quý};\n' +
            '\\draw[line width=1pt, ->] (0,0) -- (0,%s) node[left] {Triệu đồng};\n' % y_top +
            '\\node[below left] at (0,0) {$0$};\n' +
            '\\draw[line width=1pt, fill=black!15] (0.5,0) rectangle (1.1,%s); \\node[above] at (0.8,%s) {$%s$};\n' % (y_dt[0], y_dt[0], dt[0]) +
            '\\draw[line width=1pt, fill=black!45] (1.1,0) rectangle (1.7,%s); \\node[above] at (1.4,%s) {$%s$};\n' % (y_cp[0], y_cp[0], cp[0]) +
            '\\node[below] at (1.1,0) {Quý I};\n' +
            '\\draw[line width=1pt, fill=black!15] (2.3,0) rectangle (2.9,%s); \\node[above] at (2.6,%s) {$%s$};\n' % (y_dt[1], y_dt[1], dt[1]) +
            '\\draw[line width=1pt, fill=black!45] (2.9,0) rectangle (3.5,%s); \\node[above] at (3.2,%s) {$%s$};\n' % (y_cp[1], y_cp[1], cp[1]) +
            '\\node[below] at (2.9,0) {Quý II};\n' +
            '\\draw[line width=1pt, fill=black!15] (4.1,0) rectangle (4.7,%s); \\node[above] at (4.4,%s) {$%s$};\n' % (y_dt[2], y_dt[2], dt[2]) +
            '\\draw[line width=1pt, fill=black!45] (4.7,0) rectangle (5.3,%s); \\node[above] at (5.0,%s) {$%s$};\n' % (y_cp[2], y_cp[2], cp[2]) +
            '\\node[below] at (4.7,0) {Quý III};\n' +
            '\\draw[line width=1pt, fill=black!15] (5.9,0) rectangle (6.5,%s); \\node[above] at (6.2,%s) {$%s$};\n' % (y_dt[3], y_dt[3], dt[3]) +
            '\\draw[line width=1pt, fill=black!45] (6.5,0) rectangle (7.1,%s); \\node[above] at (6.8,%s) {$%s$};\n' % (y_cp[3], y_cp[3], cp[3]) +
            '\\node[below] at (6.5,0) {Quý IV};\n' +
            '\\draw[line width=1pt, fill=black!15] (7.6,3.2) rectangle (8.0,3.5) node[right, yshift=-4pt] {Doanh thu};\n' +
            '\\draw[line width=1pt, fill=black!45] (7.6,2.4) rectangle (8.0,2.7) node[right, yshift=-4pt] {Chi phí};\n' +
            '\\end{tikzpicture}\n' +
            '\\end{center}'
        )

        noidungcauhoi = ('Biểu đồ cột kép dưới đây ghi lại doanh thu và tổng chi phí vận hành (đơn vị: triệu đồng) của một cửa hàng sách trong $4$ quý năm $2025$:\n' +
                         tikz_code + '\n' +
                         'a) Tính lợi nhuận ($\\text{Doanh thu} - \\text{Chi phí}$) và tỉ suất lợi nhuận trên doanh thu ($\\dfrac{\\text{Lợi nhuận}}{\\text{Doanh thu}} \\cdot 100\\%$) của cửa hàng trong Quý III (làm tròn tỉ suất lợi nhuận đến chữ số thập phân thứ hai).\\\\' +
                         'b) Nhận xét xu hướng biến động doanh thu và lợi nhuận của cửa hàng qua $4$ quý; giải thích vì sao Quý III lại có doanh thu và lợi nhuận cao nhất trong năm đối với ngành kinh doanh sách.')

        loigiai = ('\\begin{enumEX}[a)]{1}\n' +
                   '\\item Trong Quý III, lợi nhuận của cửa hàng sách đạt:\\\\' +
                   '$$%s - %s = %s \\text{ (triệu đồng)}.$$\\\\' % (dt[2], cp[2], ln[2]) +
                   'Tỉ suất lợi nhuận trên doanh thu của cửa hàng trong Quý III là:\\\\' +
                   '$$\\dfrac{%s}{%s} \\cdot 100\\%% %s %s\\%%.$$\n' % (ln[2], dt[2], op_ts, fmt_vn(ty_suat)) +
                   '\\item Lợi nhuận các quý lần lượt là: Quý I đạt $%s$ triệu đồng; Quý II giảm xuống $%s$ triệu đồng; Quý III tăng vọt lên đỉnh điểm $%s$ triệu đồng và Quý IV giảm nhẹ còn $%s$ triệu đồng.\\\\' % (ln[0], ln[1], ln[2], ln[3]) +
                   'Giải thích: Quý III (từ tháng $7$ đến tháng $9$) trùng với dịp chuẩn bị khai giảng năm học mới nên nhu cầu mua sắm sách giáo khoa, sách tham khảo và đồ dùng học tập của học sinh tăng đột biến, giúp doanh thu và lợi nhuận đạt mức cao nhất năm.\n' +
                   '\\end{enumEX}')

    # Xuất câu tự luận
    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n' +
               '\\loigiai{ \n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
