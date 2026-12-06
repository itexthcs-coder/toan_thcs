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



def bt_dang20_p3_b2_c1_ds7(self):
    # Dạng 20: Bài toán thực tế - Cắt thanh thép thành các đoạn bằng nhau có hao hụt (kèm hình TikZ)
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        while True:
            l_doan = Decimal(random.choice(['0.35', '0.45', '0.55', '0.65']))
            hao_hut = Decimal('0.005')
            so_doan = random.randint(8, 18)
            
            # Chiều dài thanh thép nằm giữa so_doan*(l_doan + hao_hut) và (so_doan+1)*(l_doan + hao_hut)
            min_len = Decimal(so_doan) * (l_doan + hao_hut) + Decimal('0.02')
            l_thanh = min_len.quantize(Decimal('0.1'), rounding=ROUND_HALF_UP)
            if l_thanh < Decimal(so_doan) * (l_doan + hao_hut):
                l_thanh += Decimal('0.1')
            if l_thanh >= Decimal(so_doan + 1) * (l_doan + hao_hut):
                continue
            kq_str = str(so_doan)
            break
        
        s_lthanh = str(l_thanh.normalize()).replace('.', ',')
        s_ldoan = str(l_doan.normalize()).replace('.', ',')
        s_haohut = str(hao_hut.normalize()).replace('.', ',')
        tong_1_doan = l_doan + hao_hut
        s_tong1 = str(tong_1_doan.normalize()).replace('.', ',')
        
        # Tính thương làm tròn 2 chữ số thập phân để giải thích
        thuong_dec = (l_thanh / tong_1_doan).quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)
        s_thuong = str(thuong_dec).replace('.', ',')
        
        used_len = Decimal(so_doan) * tong_1_doan
        s_used = str(used_len.normalize()).replace('.', ',')
        
        tikz_code = (
            '''\\begin{center}
\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]
\\coordinate (A) at (0,0);
\\coordinate (B) at (8,0);
\\coordinate (C) at (8,0.4);
\\coordinate (D) at (0,0.4);
\\draw[line width=1pt] (A) -- (B) -- (C) -- (D) -- cycle;
\\draw[line width=1pt, dashed] (1.6,0) -- (1.6,0.4) (3.2,0) -- (3.2,0.4) (6.4,0) -- (6.4,0.4);
\\draw[line width=1pt, <->] (0,0.65) -- (1.6,0.65) node[midway, above] {$%s\\text{ m}$};
\\draw[line width=1pt, <->] (0,-0.35) -- (8,-0.35) node[midway, below] {$%s\\text{ m}$};
\\node at (4.8, 0.2) {$\\dots$};
\\end{tikzpicture}
\\end{center}'''
            % (s_ldoan, s_lthanh)
        )
        
        noidungcauhoi = (
            '''Một thanh thép dài $%s\\text{ m}$ được cắt thành các đoạn bằng nhau, mỗi đoạn dài $%s\\text{ m}$ để làm khung cửa (như hình vẽ). Biết mỗi lần cắt bằng máy sẽ làm hao hụt (mất đi) $%s\\text{ m}$ chiều dài thanh thép. Hỏi người thợ cắt được nhiều nhất bao nhiêu đoạn thép dài $%s\\text{ m}$ từ thanh thép ban đầu?\\\\
            %s'''
            % (s_lthanh, s_ldoan, s_haohut, s_ldoan, tikz_code)
        )
        
        loigiai = (
            '''Chiều dài tiêu tốn cho mỗi đoạn thép hoàn chỉnh (tính cả phần hao hụt do vết cắt) là:\\\\
            $%s + %s = %s\\text{ (m)}$.\\\\
            Thực hiện phép chia chiều dài thanh thép ban đầu cho chiều dài tiêu tốn của mỗi đoạn, ta có:\\\\
            $%s : %s \\approx %s$.\\\\
            Kiểm tra với $%s$ đoạn thép, tổng chiều dài tiêu tốn (kể cả vết cắt) là: $%s \\cdot %s = %s\\text{ (m)} < %s\\text{ (m)}$.\\\\
            Vậy người thợ cắt được nhiều nhất $%s$ đoạn thép.'''
            % (s_ldoan, s_haohut, s_tong1,
               s_lthanh, s_tong1, s_thuong,
               so_doan, so_doan, s_tong1, s_used, s_lthanh,
               kq_str)
        )
        
        dapan = '\\shortans[0]{$%s$}\n' % kq_str

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + str(dapan) +
               '\\loigiai{ \n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
