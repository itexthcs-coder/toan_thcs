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

def bt_dang17_p1_b1_c4_hh6(self):
    # Dạng 17: Tính tổng số đo các góc hoặc so sánh góc của tam giác đều, hình vuông, hình lục giác đều
    dang = random.choice(['tong_tgd', 'tong_hv', 'tong_lgd', 'hieu_goc'])

    if dang == 'tong_tgd':
        da = '$180^\\circ$'
        s = ['$120^\\circ$', '$240^\\circ$', '$360^\\circ$', '$60^\\circ$']
        das1, das2, das3 = random.sample(s, 3)
        noidungcauhoi = 'Tổng số đo tất cả các góc của một hình tam giác đều bằng:'
        loigiai = 'Tam giác đều có $3$ góc bằng nhau và mỗi góc bằng $60^\\circ$, nên tổng số đo các góc bằng $3 \\cdot 60^\\circ = 180^\\circ$.'
    elif dang == 'tong_hv':
        da = '$360^\\circ$'
        s = ['$180^\\circ$', '$270^\\circ$', '$540^\\circ$', '$720^\\circ$']
        das1, das2, das3 = random.sample(s, 3)
        noidungcauhoi = 'Tổng số đo tất cả các góc của một hình vuông bằng:'
        loigiai = 'Hình vuông có $4$ góc bằng nhau và mỗi góc bằng $90^\\circ$, nên tổng số đo các góc bằng $4 \\cdot 90^\\circ = 360^\\circ$.'
    elif dang == 'tong_lgd':
        da = '$720^\\circ$'
        s = ['$360^\\circ$', '$540^\\circ$', '$600^\\circ$', '$180^\\circ$']
        das1, das2, das3 = random.sample(s, 3)
        noidungcauhoi = 'Tổng số đo tất cả các góc của một hình lục giác đều bằng:'
        loigiai = 'Hình lục giác đều có $6$ góc bằng nhau và mỗi góc bằng $120^\\circ$, nên tổng số đo các góc bằng $6 \\cdot 120^\\circ = 720^\\circ$.'
    else:
        kieu = random.choice(['lg_tgd', 'lg_hv', 'hv_tgd'])
        if kieu == 'lg_tgd':
            da = '$60^\\circ$'
            s = ['$30^\\circ$', '$45^\\circ$', '$90^\\circ$', '$120^\\circ$']
            noidungcauhoi = 'Một góc của hình lục giác đều lớn hơn một góc của hình tam giác đều bao nhiêu độ?'
            loigiai = 'Mỗi góc của hình lục giác đều bằng $120^\\circ$, mỗi góc của tam giác đều bằng $60^\\circ$. Hiệu số đo là $120^\\circ - 60^\\circ = 60^\\circ$.'
        elif kieu == 'lg_hv':
            da = '$30^\\circ$'
            s = ['$20^\\circ$', '$40^\\circ$', '$60^\\circ$', '$90^\\circ$']
            noidungcauhoi = 'Một góc của hình lục giác đều lớn hơn một góc của hình vuông bao nhiêu độ?'
            loigiai = 'Mỗi góc của hình lục giác đều bằng $120^\\circ$, mỗi góc của hình vuông bằng $90^\\circ$. Hiệu số đo là $120^\\circ - 90^\\circ = 30^\\circ$.'
        else:
            da = '$30^\\circ$'
            s = ['$15^\\circ$', '$45^\\circ$', '$60^\\circ$', '$90^\\circ$']
            noidungcauhoi = 'Một góc của hình vuông lớn hơn một góc của hình tam giác đều bao nhiêu độ?'
            loigiai = 'Mỗi góc của hình vuông bằng $90^\\circ$, mỗi góc của tam giác đều bằng $60^\\circ$. Hiệu số đo là $90^\\circ - 60^\\circ = 30^\\circ$.'
        das1, das2, das3 = random.sample(s, 3)

    list_1 = ['\\True ' + da, das1, das2, das3]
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
