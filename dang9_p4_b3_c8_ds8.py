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


def bt_dang9_p4_b3_c8_ds8(self):
    # Dạng 9: Thống kê điểm rèn luyện và xét học bổng (Giáo dục)
    lisdang = ['1']
    dang = random.choice(lisdang)
    
    if dang == '1':
        def fmt_int(n):
            return '{:,}'.format(int(n)).replace(',', '\\,')
        
        def fmt_dec_clean(val):
            s = format(Decimal(str(val)), 'f')
            if '.' in s:
                s = s.rstrip('0').rstrip('.')
            return s.replace('.', ',')

        while True:
            n_ks = random.choice([120, 150, 160, 200])
            if n_ks == 120:
                s1 = random.choice([9, 12, 15, 18])
                s2 = random.choice([30, 33, 36, 39])
                s4 = random.choice([18, 24, 30])
                s3 = n_ks - (s1 + s2 + s4)
                n_khoa = random.choice([840, 900, 960, 1020])
            elif n_ks == 150:
                s1 = random.choice([12, 15, 18, 21])
                s2 = random.choice([39, 42, 45, 48])
                s4 = random.choice([24, 30, 36])
                s3 = n_ks - (s1 + s2 + s4)
                n_khoa = random.choice([850, 900, 950, 1050])
            elif n_ks == 160:
                s1 = random.choice([12, 16, 20, 24])
                s2 = random.choice([40, 44, 48, 52])
                s4 = random.choice([24, 32, 40])
                s3 = n_ks - (s1 + s2 + s4)
                n_khoa = random.choice([880, 920, 960, 1000])
            else:
                s1 = random.choice([16, 20, 24, 28])
                s2 = random.choice([52, 56, 60, 64])
                s4 = random.choice([30, 36, 40, 44])
                s3 = n_ks - (s1 + s2 + s4)
                n_khoa = random.choice([850, 900, 950, 1000])

            sv_hb = s3 + s4
            sv_duoi_90 = s1 + s2 + s3

            # Kiểm tra điều kiện:
            # 1. Các tần số đều dương và hợp lý (s3 > 25)
            # 2. Xác suất p_hb và p_duoi_90 đều là số thập phân hữu hạn tối đa 3 chữ số
            # 3. Kết quả dự đoán toàn khoa là số nguyên chẵn đẹp
            if s3 > 25 and (sv_hb * 1000) % n_ks == 0 and (sv_duoi_90 * 1000) % n_ks == 0:
                p_hb = Decimal(sv_hb) / Decimal(n_ks)
                p_duoi_90 = Decimal(sv_duoi_90) / Decimal(n_ks)
                val_du_doan = Decimal(n_khoa) * p_duoi_90
                if val_du_doan == int(val_du_doan):
                    du_doan_duoi_90 = int(val_du_doan)
                    break

        p_hb_str = fmt_dec_clean(p_hb)
        p_hb_pct = fmt_dec_clean(p_hb * 100)
        p_duoi_90_str = fmt_dec_clean(p_duoi_90)
        
        noidungcauhoi = ('''Kết quả đánh giá điểm rèn luyện cuối học kì I của $\%s$ sinh viên khoa Kinh tế được cho trong bảng tần số ghép nhóm sau:\\\\
\\begin{center}
\\begin{tabular}{|l|c|c|c|c|}
\\hline
Khoảng điểm & $[50; 65)$ & $[65; 80)$ & $[80; 90)$ & $[90; 100]$ \\\\
\\hline
Số sinh viên & $\%s$ & $\%s$ & $\%s$ & $\%s$ \\\\
\\hline
\\end{tabular}
\\end{center}
Theo quy chế, sinh viên đạt từ $80$ điểm trở lên mới đủ điều kiện xét học bổng khuyến khích.\\\\
a) Chọn ngẫu nhiên một sinh viên trong nhóm khảo sát, tính xác suất thực nghiệm của biến cố $H$: ``Sinh viên được chọn đủ điều kiện xét học bổng''.\\\\
b) Toàn khoa Kinh tế có $%s$ sinh viên. Hãy dự đoán có khoảng bao nhiêu sinh viên của toàn khoa không đạt loại Xuất sắc (dưới $90$ điểm)?'''
                         % (n_ks, s1, s2, s3, s4, fmt_int(n_khoa)))
        
        loigiai = ('''\\begin{enumEX}[a)]{1}
\\item Số sinh viên đạt từ $80$ điểm trở lên trong nhóm khảo sát là: $%s + %s = %s$ (sinh viên).\\\\
Vậy xác suất thực nghiệm của biến cố $H$ là $\\dfrac{%s}{%s} = %s = %s\\%%$.
\\item Số sinh viên đạt dưới $90$ điểm trong nhóm khảo sát là: $%s + %s + %s = %s$ (sinh viên) (hoặc $%s - %s = %s$).\\\\
Xác suất một sinh viên của khoa không đạt loại Xuất sắc được ước lượng là $\\dfrac{%s}{%s} = %s$.\\\\
Với toàn khoa có $%s$ sinh viên, số sinh viên không đạt loại Xuất sắc được dự đoán là: $%s \\cdot %s = %s$ (sinh viên).
\\end{enumEX}'''
                   % (s3, s4, sv_hb,
                      sv_hb, n_ks, p_hb_str, p_hb_pct,
                      s1, s2, s3, sv_duoi_90, n_ks, s4, sv_duoi_90,
                      sv_duoi_90, n_ks, p_duoi_90_str,
                      fmt_int(n_khoa), fmt_int(n_khoa), p_duoi_90_str, fmt_int(du_doan_duoi_90)))

    # Xuất câu tự luận
    content = ('\\begin{minipage}{\\textwidth}\n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n\\loigiai{\n' +
               str(loigiai) + '\n}\n' +
               '\\end{ex}\n\\end{minipage}\n\n')
    return content