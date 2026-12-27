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

def bt_dang14_p1_b1_c5_hh6(self):
    # Dạng 14: Tính tổng hoặc hiệu số trục đối xứng của các hình phẳng
    shapes = [
        ('hình bình hành (không có góc vuông, hai cạnh kề khác nhau)', 0),
        ('hình thang cân (hai đáy không bằng nhau)', 1),
        ('tam giác cân (không đều)', 1),
        ('hình chữ nhật (hai kích thước khác nhau)', 2),
        ('hình thoi (không phải hình vuông)', 2),
        ('tam giác đều', 3),
        ('hình vuông', 4),
        ('hình lục giác đều', 6)
    ]
    dang = random.choice(['tong_2', 'tong_3', 'hieu_2'])

    if dang == 'tong_2':
        h1, h2 = random.sample(shapes, 2)
        ans = h1[1] + h2[1]
        noidungcauhoi = (
            'Gọi $a$ là số trục đối xứng của một %s và $b$ là số trục đối xứng của một %s. Giá trị của $a + b$ bằng bao nhiêu?'
            % (h1[0], h2[0])
        )
        loigiai = (
            'Ta có $a = %s$ (vì %s có $%s$ trục đối xứng) và $b = %s$ (vì %s có $%s$ trục đối xứng).\\\\Vậy $a + b = %s + %s = %s$.'
            % (h1[1], h1[0], h1[1], h2[1], h2[0], h2[1], h1[1], h2[1], ans)
        )
    elif dang == 'tong_3':
        h1, h2, h3 = random.sample(shapes, 3)
        ans = h1[1] + h2[1] + h3[1]
        noidungcauhoi = (
            'Tính tổng số trục đối xứng của ba hình sau: một %s, một %s và một %s.'
            % (h1[0], h2[0], h3[0])
        )
        loigiai = (
            'Số trục đối xứng của từng hình lần lượt là $%s$, $%s$ và $%s$.\\\\Tổng số trục đối xứng của cả ba hình là: $%s + %s + %s = %s$.'
            % (h1[1], h2[1], h3[1], h1[1], h2[1], h3[1], ans)
        )
    else:
        pair = random.sample(shapes, 2)
        while pair[0][1] == pair[1][1]:
            pair = random.sample(shapes, 2)
        if pair[0][1] > pair[1][1]:
            h_lon, h_nho = pair[0], pair[1]
        else:
            h_lon, h_nho = pair[1], pair[0]
        ans = h_lon[1] - h_nho[1]
        noidungcauhoi = (
            'Số trục đối xứng của một %s nhiều hơn số trục đối xứng của một %s bao nhiêu trục?'
            % (h_lon[0], h_nho[0])
        )
        loigiai = (
            '%s có $%s$ trục đối xứng, %s có $%s$ trục đối xứng.\\\\Hiệu số trục đối xứng là: $%s - %s = %s$.'
            % (h_lon[0].capitalize(), h_lon[1], h_nho[0], h_nho[1], h_lon[1], h_nho[1], ans)
        )

    da = '$%s$' % (ans)
    cands = [x for x in [ans + 1, ans + 2, max(0, ans - 1), ans + 3, ans + 4, max(0, ans - 2)] if x != ans]
    wrongs = []
    for w in cands:
        if w not in wrongs:
            wrongs.append(w)
        if len(wrongs) == 3:
            break
    das1, das2, das3 = '$%s$' % (wrongs[0]), '$%s$' % (wrongs[1]), '$%s$' % (wrongs[2])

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
