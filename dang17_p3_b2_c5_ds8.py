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
from decimal import Decimal, ROUND_HALF_UP

def bt_dang17_p3_b2_c5_ds8(self):
    # Dạng 17 (Vận dụng): Tính góc ở tâm mới trên biểu đồ quạt tròn khi loại bỏ một hạng mục
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        while True:
            p_nc = random.randint(32, 46)
            p_vt = random.randint(24, 34)
            p_vc = random.randint(12, 24)
            p_dp = 100 - (p_nc + p_vt + p_vc)
            if 8 <= p_dp <= 18:
                tong_moi = p_nc + p_vt + p_vc
                if (p_vc * 360 * 2) % tong_moi != 0:
                    break
        goc_moi = (Decimal(str(p_vc * 360)) / Decimal(str(tong_moi))).quantize(Decimal('1'), rounding=ROUND_HALF_UP)
        kq_str = str(goc_moi)
        frac_deg = Fraction(p_vc * 360, tong_moi)
        if frac_deg.denominator == 1:
            deg_expr = '%s^\\circ' % frac_deg.numerator
        else:
            deg_expr = '\\dfrac{%s}{%s}^\\circ \\approx %s^\\circ' % (frac_deg.numerator, frac_deg.denominator, kq_str)

        noidungcauhoi = ("""Một biểu đồ hình quạt tròn biểu diễn $4$ loại chi phí của một dự án gồm: Nhân công ($%s\\%%$), Vật tư ($%s\\%%$), Vận chuyển ($%s\\%%$) và Dự phòng ($%s\\%%$). Nếu loại bỏ khoản Dự phòng và vẽ lại biểu đồ hình quạt tròn mới chỉ cho $3$ khoản còn lại (giữ nguyên giá trị tiền của từng khoản), thì hình quạt biểu diễn chi phí Vận chuyển mới có góc ở tâm bằng bao nhiêu độ (làm tròn kết quả đến hàng đơn vị)?"""
                         % (p_nc, p_vt, p_vc, p_dp))

        loigiai = ("""Khi loại bỏ khoản Dự phòng ($%s\\%%$), tổng tỉ trọng của $3$ khoản chi phí còn lại so với tổng ban đầu là:
        $$%s\\%% + %s\\%% + %s\\%% = %s\\%%.$$
        Tỉ lệ mới của chi phí Vận chuyển trong tổng $3$ khoản còn lại là $\\dfrac{%s}{%s}$.\\\\
        Do đó, hình quạt biểu diễn chi phí Vận chuyển mới có góc ở tâm bằng:
        $$\\dfrac{%s}{%s} \\cdot 360^\\circ = %s.$$"""
                   % (p_dp, p_nc, p_vt, p_vc, tong_moi, p_vc, tong_moi, p_vc, tong_moi, deg_expr))

    # Đáp án
    dapan = '\\shortans[0]{$%s$}\n' % (str(kq_str))

    # Xuất câu trắc nghiệm
    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + str(dapan) +
               '\\loigiai{ \n' +
               str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
