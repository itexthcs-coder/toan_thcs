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



def bt_dang13_p3_b2_c1_ds7(self):
    # Dạng 13: Tìm số hạng thứ 5 của dãy số hữu tỉ theo quy luật u_{n+1} = u_n * k + m
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        while True:
            u1 = Decimal(random.choice(['-0.25', '0.25', '-0.5', '0.5', '-0.75']))
            k = Decimal(random.choice(['-2', '2']))
            m = Decimal(random.choice(['0.5', '-0.5', '1.5', '-1.5']))
            
            u = [u1]
            for _ in range(4):
                u.append(u[-1] * k + m)
            u5 = u[-1]
            kq_str = str(int(u5)) if u5 == int(u5) else str(u5.normalize()).replace('.', ',')
            if len(kq_str) <= 4 and -999 < float(u5) < 9999:
                break
        
        def f_dec(d):
            return str(int(d)) if d == int(d) else str(d.normalize()).replace('.', ',')
            
        s_u = [f_dec(x) for x in u]
        s_k = f_dec(k)
        s_m = f_dec(abs(m))
        dau_m = "+" if m > 0 else "-"
        
        noidungcauhoi = (
            '''Cho dãy số hữu tỉ gồm $5$ số hạng được biểu diễn trong bảng sau:\\\\
            \\begin{center}
            \\begin{tabular}{|c|c|c|c|c|c|}
            \\hline
            Số hạng & Thứ nhất & Thứ hai & Thứ ba & Thứ tư & Thứ năm \\\\
            \\hline
            Giá trị & $%s$ & $?$ & $?$ & $?$ & $?$ \\\\
            \\hline
            \\end{tabular}
            \\end{center}
            Biết rằng kể từ số hạng thứ hai, mỗi số hạng bằng số hạng đứng ngay trước nó nhân với $\\left(%s\\right)$ rồi %s $%s$. Tìm giá trị của số hạng thứ năm.'''
            % (s_u[0], s_k, "cộng thêm" if m > 0 else "trừ đi", s_m)
        )
        
        loigiai = (
            '''Áp dụng quy luật của dãy số, ta lần lượt tính các số hạng tiếp theo:\\\\
            - Số hạng thứ hai là: $\\left(%s\\right) \\cdot \\left(%s\\right) %s %s = %s$.\\\\
            - Số hạng thứ ba là: $\\left(%s\\right) \\cdot \\left(%s\\right) %s %s = %s$.\\\\
            - Số hạng thứ tư là: $\\left(%s\\right) \\cdot \\left(%s\\right) %s %s = %s$.\\\\
            - Số hạng thứ năm là: $\\left(%s\\right) \\cdot \\left(%s\\right) %s %s = %s$.'''
            % (s_u[0], s_k, dau_m, s_m, s_u[1],
               s_u[1], s_k, dau_m, s_m, s_u[2],
               s_u[2], s_k, dau_m, s_m, s_u[3],
               s_u[3], s_k, dau_m, s_m, s_u[4])
        )
        
        dapan = '\\shortans[0]{$%s$}\n' % kq_str

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + str(dapan) +
               '\\loigiai{ \n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
