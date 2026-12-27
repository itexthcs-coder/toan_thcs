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

def bt_dang11_p1_b2_c5_hh6(self):
    # Dạng 11: Phân loại hình theo bộ tiêu chí vừa có tâm đối xứng vừa có trục đối xứng hoặc chỉ có một
    ca_hai = [
        'Hình vuông',
        'Hình chữ nhật (hai cạnh kề khác nhau)',
        'Hình thoi (hai đường chéo khác nhau)',
        'Hình lục giác đều',
        'Hình tròn',
        'Đoạn thẳng'
    ]
    chi_tam = [
        'Hình bình hành (hai cạnh kề khác nhau, không có góc vuông)',
        'Chữ cái in hoa cân đối $N$',
        'Chữ cái in hoa cân đối $S$',
        'Chữ cái in hoa cân đối $Z$'
    ]
    chi_truc = [
        'Hình tam giác đều',
        'Hình thang cân (hai đáy không bằng nhau)',
        'Hình tam giác cân (không đều)',
        'Chữ cái in hoa cân đối $A$',
        'Chữ cái in hoa cân đối $M$'
    ]
    khong_ca_hai = [
        'Tam giác có $3$ cạnh đôi một khác nhau',
        'Hình thang vuông',
        'Chữ cái in hoa cân đối $F$',
        'Chữ cái in hoa cân đối $G$'
    ]

    loai = random.choice(['ca_hai', 'chi_tam', 'chi_truc', 'khong_ca_hai'])
    if loai == 'ca_hai':
        da = random.choice(ca_hai)
        das1, das2, das3 = random.choice(chi_tam), random.choice(chi_truc), random.choice(khong_ca_hai)
        noidungcauhoi = 'Hình nào sau đây VỪA có tâm đối xứng, VỪA có trục đối xứng?'
        loigiai = '%s vừa có tâm đối xứng vừa có trục đối xứng. Ba hình còn lại hoặc chỉ có tâm đối xứng, hoặc chỉ có trục đối xứng, hoặc không có cả hai.' % (da)
    elif loai == 'chi_tam':
        da = random.choice(chi_tam)
        das1, das2, das3 = random.choice(ca_hai), random.choice(chi_truc), random.choice(khong_ca_hai)
        noidungcauhoi = 'Hình nào sau đây CHỈ có tâm đối xứng mà KHÔNG có trục đối xứng?'
        loigiai = '%s chỉ có tâm đối xứng và không có trục đối xứng nào.' % (da)
    elif loai == 'chi_truc':
        da = random.choice(chi_truc)
        das1, das2, das3 = random.choice(ca_hai), random.choice(chi_tam), random.choice(khong_ca_hai)
        noidungcauhoi = 'Hình nào sau đây CHỈ có trục đối xứng mà KHÔNG có tâm đối xứng?'
        loigiai = '%s chỉ có trục đối xứng và không có tâm đối xứng.' % (da)
    else:
        da = random.choice(khong_ca_hai)
        das1, das2, das3 = random.choice(ca_hai), random.choice(chi_tam), random.choice(chi_truc)
        noidungcauhoi = 'Hình nào sau đây KHÔNG có tâm đối xứng và cũng KHÔNG có trục đối xứng?'
        loigiai = '%s không có cả trục đối xứng lẫn tâm đối xứng.' % (da)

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
