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

def bt_dang11_p1_b1_c5_hh6(self):
    # Dạng 11: Phân loại các chữ cái in hoa có trục đối xứng
    co_truc = ['A', 'B', 'C', 'D', 'E', 'H', 'I', 'M', 'O', 'T', 'U', 'V', 'W', 'X', 'Y']
    khong_truc = ['F', 'G', 'J', 'L', 'N', 'P', 'Q', 'R', 'S', 'Z']
    dang = random.choice(['tim_co', 'tim_khong', 'dem_so', 'chon_nhom'])

    if dang == 'tim_co':
        c_true = random.choice(co_truc)
        c_f = random.sample(khong_truc, 3)
        da = 'Chữ cái $%s$' % (c_true)
        das1 = 'Chữ cái $%s$' % (c_f[0])
        das2 = 'Chữ cái $%s$' % (c_f[1])
        das3 = 'Chữ cái $%s$' % (c_f[2])
        noidungcauhoi = 'Xét các chữ cái in hoa viết theo nét cân đối, chữ cái nào sau đây có trục đối xứng?'
        loigiai = (
            'Trong bốn chữ cái đã cho, chữ cái $%s$ có trục đối xứng (có thể gấp đôi để hai phần chồng khít lên nhau). Các chữ cái $%s, %s, %s$ không có trục đối xứng.'
            % (c_true, c_f[0], c_f[1], c_f[2])
        )
    elif dang == 'tim_khong':
        c_true = random.choice(khong_truc)
        c_f = random.sample(co_truc, 3)
        da = 'Chữ cái $%s$' % (c_true)
        das1 = 'Chữ cái $%s$' % (c_f[0])
        das2 = 'Chữ cái $%s$' % (c_f[1])
        das3 = 'Chữ cái $%s$' % (c_f[2])
        noidungcauhoi = 'Xét các chữ cái in hoa viết theo nét cân đối, chữ cái nào sau đây KHÔNG có trục đối xứng?'
        loigiai = (
            'Các chữ cái $%s, %s, %s$ đều có trục đối xứng. Riêng chữ cái $%s$ không có đường thẳng nào chia nó thành hai phần chồng khít lên nhau khi gấp.'
            % (c_f[0], c_f[1], c_f[2], c_true)
        )
    elif dang == 'dem_so':
        k = random.choice([2, 3, 4])
        nhom_co = random.sample(co_truc, k)
        nhom_khong = random.sample(khong_truc, 6 - k)
        tat_ca = nhom_co + nhom_khong
        random.shuffle(tat_ca)
        day_chu = ', '.join(['$%s$' % c for c in tat_ca])
        co_str = ', '.join(['$%s$' % c for c in sorted(nhom_co)])
        khong_str = ', '.join(['$%s$' % c for c in sorted(nhom_khong)])
        da = '$%s$' % (k)
        pool = [i for i in [1, 2, 3, 4, 5, 6] if i != k]
        w = random.sample(pool, 3)
        das1, das2, das3 = '$%s$' % (w[0]), '$%s$' % (w[1]), '$%s$' % (w[2])
        noidungcauhoi = (
            'Cho dãy gồm $6$ chữ cái in hoa viết theo nét cân đối: %s. Có bao nhiêu chữ cái trong dãy trên có trục đối xứng?'
            % (day_chu)
        )
        loigiai = (
            'Trong dãy đã cho:\\\\- Các chữ cái có trục đối xứng gồm: %s (có $%s$ chữ cái).\\\\- Các chữ cái không có trục đối xứng gồm: %s.\\\\Vậy có tất cả $%s$ chữ cái có trục đối xứng.'
            % (co_str, k, khong_str, k)
        )
    else:
        g_true = random.sample(co_truc, 3)
        g_f1 = random.sample(co_truc, 2) + random.sample(khong_truc, 1)
        g_f2 = random.sample(co_truc, 1) + random.sample(khong_truc, 2)
        g_f3 = random.sample(khong_truc, 3)
        random.shuffle(g_f1)
        random.shuffle(g_f2)
        da = '$%s$, $%s$, $%s$' % (g_true[0], g_true[1], g_true[2])
        das1 = '$%s$, $%s$, $%s$' % (g_f1[0], g_f1[1], g_f1[2])
        das2 = '$%s$, $%s$, $%s$' % (g_f2[0], g_f2[1], g_f2[2])
        das3 = '$%s$, $%s$, $%s$' % (g_f3[0], g_f3[1], g_f3[2])
        noidungcauhoi = 'Nhóm chữ cái in hoa (viết theo nét cân đối) nào sau đây mà TẤT CẢ các chữ cái đều có trục đối xứng?'
        loigiai = (
            'Cả ba chữ cái $%s$, $%s$, $%s$ đều có trục đối xứng. Ba nhóm còn lại đều chứa ít nhất một chữ cái không có trục đối xứng (thuộc các chữ như $F, G, J, L, N, P, Q, R, S, Z$).'
            % (g_true[0], g_true[1], g_true[2])
        )

    list_1 = ['\\True ' + str(da), str(das1), str(das2), str(das3)]
    random.shuffle(list_1)

    content = (
        '\\begin{minipage}{\\textwidth} \n' +
        '\\begin{ex}\n' +
        str(noidungcauhoi) + '\n\\choice \n' +
        '{' + str(list_1[0]) + '}\n' +
        '{' + str(list_1[1]) + '}\n' +
        '{' + str(list_1[2]) + '}\n' +
        '{' + str(list_1[3]) + '}\n' +
        '\\loigiai{' + str(loigiai) + '}\n' +
        '\\end{ex}\n \\end{minipage} \n\n'
    )
    return content
