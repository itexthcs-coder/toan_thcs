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

def fmt_vn(val):
    if isinstance(val, Fraction):
        if val.denominator == 1:
            return str(val.numerator)
        if val.denominator in (2, 4, 5, 8, 10, 16, 20, 25, 40, 50, 100):
            s = f"{float(val):g}".replace('.', ',')
            return s
        return "\\dfrac{%s}{%s}" % (val.numerator, val.denominator)
    if isinstance(val, (float, Decimal)):
        s = f"{val:g}".replace('.', ',')
        return s
    return str(val)

def bt_dang18_p4_b4_c9_hh8(self):
    # Dạng 18: Ứng dụng thực tế - Dùng gương phẳng đo chiều cao tháp truyền hình
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        md = random.choice([1.2, 1.5, 1.6, 2.0])
        cd = random.choice([1.5, 1.65, 1.8])
        k = random.choice([12, 15, 16, 20])
        bm = round(k * md, 2)
        ab = round(k * cd, 2)

        s_md = fmt_vn(md)
        s_cd = fmt_vn(cd)
        s_bm = fmt_vn(bm)
        s_ab = fmt_vn(ab)

        hinh_ve = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (B) at (0,0);\n'
            '\\coordinate (A) at (0,3.2);\n'
            '\\coordinate (M) at (3.2,0);\n'
            '\\coordinate (D) at (4.8,0);\n'
            '\\coordinate (C) at (4.8,1.6);\n'
            '\\draw[line width=1pt] (B)--(A) (B)--(D) (D)--(C) (A)--(M) (M)--(C);\n'
            '\\draw (B) rectangle ($(B)+(0.22,0.22)$);\n'
            '\\draw (D) rectangle ($(D)+(-0.22,0.22)$);\n'
            '\\fill (B) circle (1pt) node[below left] {$B$};\n'
            '\\fill (A) circle (1pt) node[above] {$A$};\n'
            '\\fill (M) circle (1pt) node[below] {$M$};\n'
            '\\fill (D) circle (1pt) node[below right] {$D$};\n'
            '\\fill (C) circle (1pt) node[above] {$C$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )

        noidungcauhoi = (
            '''Để ước lượng chiều cao của một cột phát sóng viễn thông dựng thẳng đứng trên mặt đất phẳng, một kỹ thuật viên đặt một chiếc gương phẳng nằm ngửa trên mặt đất tại điểm $M$, cách chân cột phát sóng $B$ một khoảng $%s\\text{ m}$. Kỹ thuật viên lùi ra xa gương theo đường thẳng kéo dài từ $B$ qua $M$ đến điểm $D$ cách gương $%s\\text{ m}$ thì vừa vặn nhìn thấy đỉnh $A$ của cột phát sóng phản chiếu ở chính giữa gương. Biết chiều cao từ mặt đất đến tầm mắt $C$ của kỹ thuật viên là $%s\\text{ m}$ và theo định luật phản xạ ánh sáng, tia tới và tia phản xạ tạo với mặt phẳng gương hai góc bằng nhau ($\\widehat{AMB} = \\widehat{CMD}$). Hãy tính chiều cao $AB$ của cột phát sóng.'''
            % (s_bm, s_md, s_cd)
        )

        loigiai = (
            '''%s
Ta mô hình hóa bài toán bằng hai tam giác vuông $\\Delta ABM$ (vuông tại $B$) và $\\Delta CDM$ (vuông tại $D$).\\\\
\\begin{center}
\\begin{tabular}{|c|c|c|c|}
\\hline
Đại lượng & Khoảng cách $BM$ & Khoảng cách $MD$ & Tầm mắt $CD$ \\\\
\\hline
Giá trị (m) & $%s$ & $%s$ & $%s$ \\\\
\\hline
\\end{tabular}
\\end{center}
Xét hai tam giác vuông $\\Delta ABM$ (vuông tại $B$) và $\\Delta CDM$ (vuông tại $D$) có:\\\\
$\\widehat{AMB} = \\widehat{CMD}$ (theo định luật phản xạ ánh sáng).\\\\
Do đó $\\Delta ABM \\backsim \\Delta CDM$ (một cặp góc nhọn bằng nhau).\\\\
Suy ra tỉ số các cạnh tương ứng:\\\\
$\\dfrac{AB}{CD} = \\dfrac{BM}{DM} \\Rightarrow AB = \\dfrac{CD \\cdot BM}{DM} = \\dfrac{%s \\cdot %s}{%s} = %s\\text{ (m)}$.\\\\
Vậy chiều cao $AB$ của cột phát sóng là $%s\\text{ m}$.'''
            % (hinh_ve, s_bm, s_md, s_cd, s_cd, s_bm, s_md, s_ab, s_ab)
        )

    content = ('\\begin{minipage}{\\textwidth}\n'
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n\\loigiai{\n' +
               str(loigiai) + '\n}\n'
               '\\end{ex}\n\\end{minipage}\n\n')
    return content
