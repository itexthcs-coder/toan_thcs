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
from mpl_toolkits.mplot3d import Axes3D


def bt_dang16_p4_b2_c7_ds9(self):
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        def fmt_vn(d):
            s = str(d)
            if '.' in s:
                s = s.rstrip('0').rstrip('.')
            return s.replace('.', ',')

        n_days = random.choice([20, 25, 30, 40, 50])
        step = 100 // math.gcd(n_days, 100)
        while True:
            p_nang = random.choice([p for p in range(35, 61, step)])
            p_ram = random.choice([p for p in range(20, 41, step)])
            p_mua = 100 - p_nang - p_ram
            if 10 <= p_mua <= 35:
                break

        d_nang = (n_days * p_nang) // 100
        d_ram = (n_days * p_ram) // 100
        d_mua = (n_days * p_mua) // 100
        p_ok = p_nang + p_ram

        noidungcauhoi = (
            'Thống kê tình hình thời tiết trong $%s$ ngày khảo sát tại một vùng du lịch biển cho kết quả: Trời nắng ($%s$ ngày), Trời râm mát ($%s$ ngày), Trời mưa ($%s$ ngày).\\\\ '
            'a) Lập bảng tần số tương đối cho dữ liệu trên.\\\\ '
            'b) Một đoàn khách muốn tổ chức hoạt động cắm trại trên bãi biển (yêu cầu trời nắng hoặc râm mát). Hãy ước lượng xác suất để một ngày bất kì trong đợt khảo sát tại đây thỏa mãn điều kiện tổ chức cắm trại.'
        ) % (n_days, d_nang, d_ram, d_mua)

        loigiai = (
            '\\begin{enumEX}[a)]{1}\n'
            '\\item Tần số tương đối của các trạng thái thời tiết là: Trời nắng ($\\dfrac{%s}{%s} \\cdot 100\\%% = %s\\%%$), Trời râm mát ($\\dfrac{%s}{%s} \\cdot 100\\%% = %s\\%%$), Trời mưa ($\\dfrac{%s}{%s} \\cdot 100\\%% = %s\\%%$).\\\\ '
            '\\begin{center}\n'
            '\\begin{tabular}{|l|c|c|c|}\n'
            '\\hline\n'
            'Thời tiết & Trời nắng & Trời râm mát & Trời mưa \\\\ \n'
            '\\hline\n'
            'Tần số tương đối & $%s\\%%$ & $%s\\%%$ & $%s\\%%$ \\\\ \n'
            '\\hline\n'
            '\\end{tabular}\n'
            '\\end{center}\n'
            '\\item Xác suất ước lượng để một ngày bất kì thỏa mãn điều kiện tổ chức cắm trại (trời nắng hoặc râm mát) là: $%s\\%% + %s\\%% = %s\\%%$.\n'
            '\\end{enumEX}'
        ) % (d_nang, n_days, p_nang, d_ram, n_days, p_ram, d_mua, n_days, p_mua, p_nang, p_ram, p_mua, p_nang, p_ram, p_ok)
    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) +
               '\\loigiai{ \n' +
               str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
