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
import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QTreeWidget, QTreeWidgetItem, QCheckBox, QFileDialog, QVBoxLayout, QTextEdit, QPushButton, QWidget, QLabel, QLineEdit, QDialog, QAction, QMessageBox
from sympy import *
from sympy.abc import x
import sympy as sp
from sympy import symbols,sqrt,evaluate,Subs,latex, Rational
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
from PyQt5.QtWidgets import QDialog, QVBoxLayout, QLabel, QLineEdit, QPushButton, QMessageBox
from decimal import Decimal, ROUND_HALF_UP

def bt_dang2_p4_b1_c5_ds7(self):
    # Dạng 2: Chuyển hóa dữ liệu định lượng thành dữ liệu định tính có thứ tự
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        moc1 = random.choice([8.0, 8.5])
        moc2 = random.choice([9.5, 10.0])
        moc1_s = str(moc1).replace('.', ',')
        moc2_s = str(moc2).replace('.', ',')

        vals = [
            round(moc1 - 0.4, 1),
            round(moc1 - 0.1, 1),
            round(moc1, 1),
            round((moc1 + moc2) / 2, 1),
            round(moc2, 1),
            round(moc2 + 0.3, 1),
            round(moc2 + 0.7, 1)
        ]
        random.shuffle(vals)
        vals_s = [str(v).replace('.', ',') for v in vals]

        xep_loai = []
        so_tot = 0
        so_dat = 0
        so_chuadat = 0
        for v in vals:
            if v < moc1:
                xep_loai.append('Tốt')
                so_tot += 1
            elif v <= moc2:
                xep_loai.append('Đạt')
                so_dat += 1
            else:
                xep_loai.append('Chưa đạt')
                so_chuadat += 1

        sap_xep = ['Tốt'] * so_tot + ['Đạt'] * so_dat + ['Chưa đạt'] * so_chuadat
        day_so_str = ";\\ ".join(vals_s)
        day_xl_str = ";\\ ".join(xep_loai)
        day_sx_str = ";\\ ".join(sap_xep)

        noidungcauhoi = (
            '''Kết quả kiểm tra chạy cự li $60\\text{ m}$ (tính theo giây) của $7$ học sinh được ghi lại như sau:
$$%s.$$
Quy định xếp loại thể lực: thời gian chạy dưới $%s$ giây xếp loại \\textit{Tốt}; từ $%s$ giây đến $%s$ giây xếp loại \\textit{Đạt}; trên $%s$ giây xếp loại \\textit{Chưa đạt}.\\\\
a) Hãy chuyển dãy số liệu trên thành dãy dữ liệu xếp loại tương ứng và cho biết dãy dữ liệu mới thuộc loại nào?\\\\
b) Sắp xếp dãy dữ liệu mới thu được theo thứ tự giảm dần về mức độ thành tích.'''
            % (day_so_str, moc1_s, moc1_s, moc2_s, moc2_s)
        )

        loigiai = (
            '''\\begin{enumEX}[a)]{1}
\\item Đối chiếu từng kết quả chạy với quy định xếp loại, ta thu được dãy dữ liệu tương ứng là:
$$%s.$$
Dãy dữ liệu mới thu được là \\textbf{dữ liệu không là số} (dữ liệu định tính) và \\textbf{có thể sắp xếp thứ tự}.
\\item Sắp xếp dãy dữ liệu theo thứ tự giảm dần về mức độ thành tích (từ mức cao nhất là \\textit{Tốt} đến thấp nhất là \\textit{Chưa đạt}), ta được:
$$%s.$$
\\begin{center}
\\begin{tabular}{|c|c|c|c|}
\\hline
Mức xếp loại & Tốt & Đạt & Chưa đạt \\\\
\\hline
Số học sinh & $%s$ & $%s$ & $%s$ \\\\
\\hline
\\end{tabular}
\\end{center}
\\end{enumEX}'''
            % (day_xl_str, day_sx_str, so_tot, so_dat, so_chuadat)
        )

    content = (
        '\\begin{minipage}{\\textwidth}\n'
        '\\begin{ex}\n'
        + str(noidungcauhoi) + '\n'
        '\\loigiai{\n' + str(loigiai) + '\n}\n'
        '\\end{ex}\n'
        '\\end{minipage}\n\n'
    )
    return content
