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


def bt_dang16_p3_b5_c9_hh8(self):
    # Dạng 16: Ứng dụng thực tế - Điều chỉnh khoảng cách máy chiếu tới màn chiếu
    lisdang = ['1']
    dang = random.choice(lisdang)
    
    if dang == '1':
        k = random.choice([2, 3, 4])
        r_nho = Decimal(random.randint(8, 15)) / Decimal(10)
        r_lon = r_nho + Decimal(random.randint(4, 12)) / Decimal(10)
        # Chọn d_lon sao cho d_nho đẹp
        d_nho = Decimal(random.randint(20, 35)) / Decimal(10)
        # Đặt chuẩn theo tỉ số nguyên hoặc thập phân gọn:
        m = random.randint(3, 5)
        n = random.randint(2, m - 1)
        t = Decimal(random.randint(4, 8)) / Decimal(10)
        r_lon = Decimal(m) * t
        r_nho = Decimal(n) * t
        u = Decimal(random.randint(10, 15)) / Decimal(10)
        d_lon = Decimal(m) * u
        d_nho = Decimal(n) * u
        dich_chuyen = d_lon - d_nho
        
        d_lon_s = str(d_lon).replace('.', ',')
        r_lon_s = str(r_lon).replace('.', ',')
        r_nho_s = str(r_nho).replace('.', ',')
        d_nho_s = str(d_nho).replace('.', ',')
        dc_s = str(dich_chuyen).replace('.', ',')
        
        hinhve = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (O) at (0,1.5);\n'
            '\\coordinate (A1) at (2.8,2.3);\n'
            '\\coordinate (B1) at (2.8,0.7);\n'
            '\\coordinate (A) at (5.0,2.93);\n'
            '\\coordinate (B) at (5.0,0.07);\n'
            '\\coordinate (H1) at (2.8,1.5);\n'
            '\\coordinate (H) at (5.0,1.5);\n'
            '\\draw[line width=1pt] (O)--(A)--(B)--cycle (A1)--(B1);\n'
            '\\draw[line width=1pt, dashed] (O)--(H);\n'
            '\\fill (O) circle (1pt) node[left] {$O$};\n'
            '\\fill (A1) circle (1pt) node[above] {$A\'$};\n'
            '\\fill (B1) circle (1pt) node[below] {$B\'$};\n'
            '\\fill (A) circle (1pt) node[above right] {$A$};\n'
            '\\fill (B) circle (1pt) node[below right] {$B$};\n'
            '\\fill (H1) circle (1pt) node[below left] {$H\'$};\n'
            '\\fill (H) circle (1pt) node[right] {$H$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )
        
        noidungcauhoi = (
            '''Một máy chiếu phim đặt cách màn chiếu $%s\\text{ m}$ thì chiếu được một khung hình chữ nhật có chiều rộng $%s\\text{ m}$. Nếu muốn khung hình trên màn chiếu thu nhỏ lại còn chiều rộng $%s\\text{ m}$ (giữ nguyên tiêu cự ống kính) thì cần di chuyển máy chiếu lại gần màn chiếu thêm một đoạn bao nhiêu mét?%s'''
            % (d_lon_s, r_lon_s, r_nho_s, hinhve)
        )
        
        loigiai = (
            '''Mô hình hóa bài toán bằng hai tam giác đồng dạng phối cảnh tâm $O$ (vị trí ống kính máy chiếu): $\\triangle OA\'B\' \\backsim \\triangle OAB$ với $A\'B\' // AB$.\\
Gọi $OH\'$ và $OH$ lần lượt là khoảng cách từ máy chiếu đến màn chiếu ở vị trí mới và vị trí ban đầu.\\
Ta có tỉ số đồng dạng $\\dfrac{OH\'}{OH} = \\dfrac{A\'B\'}{AB} = \\dfrac{%s}{%s} = \\dfrac{%s}{%s}$.\\
Suy ra khoảng cách mới từ máy chiếu đến màn chiếu là $OH\' = \\dfrac{%s}{%s} \\cdot %s = %s\\text{ (m)}$.\\
Vậy cần di chuyển máy chiếu lại gần màn chiếu thêm một đoạn là $%s - %s = %s\\text{ (m)}$.'''
            % (r_nho_s, r_lon_s, n, m, n, m, d_lon_s, d_nho_s, d_lon_s, d_nho_s, dc_s)
        )
        
        dapan = '\\shortans[0]{$%s$}\n' % str(dc_s)

    content = (
        '\\begin{minipage}{\\textwidth} \n'
        '\\begin{ex}\n' +
        str(noidungcauhoi) + str(dapan) +
        '\\loigiai{ \n' + str(loigiai) + '}\n'
        '\\end{ex}\n \\end{minipage} \n\n'
    )
    return content
