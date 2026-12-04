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

def bt_dang8_p1_b1_c1_ds7(self):
    # Dạng 8: Đọc tọa độ điểm biểu diễn số hữu tỉ âm trên trục số
    lisdang = ['1']
    dang = random.choice(lisdang)
    
    if dang == '1':
        mau, tu = random.choice([(3, 4), (3, 5), (4, 5), (4, 7), (5, 6), (5, 7)])
        nguyen = tu // mau
        diem = random.choice(['B', 'D', 'E', 'N'])

        ticks = []
        total_ticks = 2 * mau
        scale_x = 4.5 / total_ticks
        for i in range(-total_ticks, 1):
            x_pos = round(i * scale_x, 3)
            if i == 0:
                ticks.append('\\draw[line width=1pt] (%s,-0.12) -- (%s,0.12) node[below=6pt] {$0$};' % (x_pos, x_pos))
            elif i == -mau:
                ticks.append('\\draw[line width=1pt] (%s,-0.12) -- (%s,0.12) node[below=6pt] {$-1$};' % (x_pos, x_pos))
            elif i == -2 * mau:
                ticks.append('\\draw[line width=1pt] (%s,-0.12) -- (%s,0.12) node[below=6pt] {$-2$};' % (x_pos, x_pos))
            else:
                ticks.append('\\draw[line width=1pt] (%s,-0.07) -- (%s,0.07);' % (x_pos, x_pos))
        x_diem = round(-tu * scale_x, 3)
        ticks_str = '\n'.join(ticks)

        tikz_hinh = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\draw[->, line width=1pt] (-5.0,0) -- (0.7,0);\n'
            '%s\n'
            '\\fill (%s,0) circle (1pt) node[above=5pt] {$%s$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        ) % (ticks_str, x_diem, diem)

        da = '$-\\frac{%s}{%s}$' % (tu, mau)
        s = [
            '$-\\frac{%s}{%s}$' % (mau, tu),
            '$\\frac{%s}{%s}$' % (tu, mau),
            '$-%s\\frac{%s}{%s}$' % (nguyen, mau, tu)
        ]
        das1 = random.choice(s)
        s.remove(das1)
        das2 = random.choice(s)
        s.remove(das2)
        das3 = random.choice(s)

        noidungcauhoi = ('Trên trục số như hình vẽ dưới đây, đoạn thẳng đơn vị từ $-1$ đến $0$ được chia thành $%s$ phần bằng nhau. Điểm $%s$ nằm trước (bên trái) gốc $O$ và cách $O$ một đoạn bằng $%s$ đơn vị mới.%sĐiểm $%s$ biểu diễn số hữu tỉ nào?' % (mau, diem, tu, tikz_hinh, diem))

        da_d = ('\\True ' + str(da))
        da_s1 = str(das1)
        da_s2 = str(das2)
        da_s3 = str(das3)

        list_1 = [da_d, da_s1, da_s2, da_s3]
        random.shuffle(list_1)

        loigiai = ('Vì đoạn thẳng đơn vị từ $-1$ đến $0$ được chia thành $%s$ phần bằng nhau nên mỗi đơn vị mới bằng $\\frac{1}{%s}$ đơn vị cũ.\\\\Điểm $%s$ nằm trước (bên trái) gốc $O$ nên biểu diễn một số hữu tỉ âm, và cách gốc $O$ một đoạn bằng $%s$ đơn vị mới nên điểm $%s$ biểu diễn số hữu tỉ $-\\frac{%s}{%s}$.' % (mau, mau, diem, tu, diem, tu, mau))

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n\\choice \n' +
               '{' + str(list_1[1]) + '}\n' +
               '{' + str(list_1[2]) + '}\n' +
               '{' + str(list_1[3]) + '}\n' +
               '{' + str(list_1[0]) + '}\n' +
               '\\loigiai{' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
