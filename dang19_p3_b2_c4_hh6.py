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

def bt_dang19_p3_b2_c4_hh6(self):
    # Chon (a, b, c, k) sao cho cv * k < 1000 cm va chia het cho 5 hoac 25 -> met <= 9,99 va len <= 4
    configs = [
        (30, 50, 25, 3),  # 130 * 3 = 390 -> 3,9
        (30, 50, 25, 5),  # 130 * 5 = 650 -> 6,5
        (30, 50, 25, 7),  # 130 * 7 = 910 -> 9,1
        (25, 50, 25, 3),  # 125 * 3 = 375 -> 3,75
        (25, 50, 25, 5),  # 125 * 5 = 625 -> 6,25
        (25, 50, 25, 7),  # 125 * 7 = 875 -> 8,75
        (20, 40, 25, 4),  # 110 * 4 = 440 -> 4,4
        (20, 40, 25, 6),  # 110 * 6 = 660 -> 6,6
        (35, 65, 25, 3),  # 150 * 3 = 450 -> 4,5
        (35, 65, 25, 5),  # 150 * 5 = 750 -> 7,5
        (20, 55, 25, 5),  # 125 * 5 = 625 -> 6,25
    ]
    a, b, c, k = random.choice(configs)
    cv_1 = a + b + 2 * c
    tong_cm = cv_1 * k
    tong_m = (Decimal(str(tong_cm)) / Decimal('100')).normalize()
    kq_str = str(int(tong_m)) if tong_m == tong_m.to_integral_value() else str(tong_m).replace('.', ',')

    noidungcauhoi = ('Một thợ thủ công cắt $%s$ tấm vải hình thang cân giống nhau, mỗi tấm có đáy nhỏ $%s\\text{ cm}$, đáy lớn $%s\\text{ cm}$ và cạnh bên $%s\\text{ cm}$. Để may dây ren bọc kín xung quanh chu vi của cả $%s$ tấm vải đó thì cần ít nhất bao nhiêu mét dây ren? (Viết kết quả dưới dạng số thập phân dùng dấu phẩy).' % (k, a, b, c, k))
    loigiai = (
        'Chu vi mỗi tấm vải hình thang cân là: $%s + %s + 2 \\cdot %s = %s\\text{ (cm)}$.\\\\'
        'Tổng chiều dài dây ren cho $%s$ tấm vải là: $%s \\cdot %s = %s\\text{ (cm)} = %s\\text{ m}$.\\\\'
        'Vậy đáp án là $%s$.' % (a, b, c, cv_1, k, cv_1, k, tong_cm, kq_str, kq_str)
    )

    dapan = '\\shortans[0]{$%s$}\n' % (str(kq_str))
    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + str(dapan) +
               '\\loigiai{ \n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
