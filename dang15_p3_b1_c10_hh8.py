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


def bt_dang15_p3_b1_c10_hh8(self):
    # Dạng 15: Tính độ thay đổi thể tích của hình chóp tam giác đều khi thay đổi diện tích đáy và chiều cao
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        s_cu = random.choice([24, 27, 30, 33, 36, 42, 45, 48, 54, 60])
        h_cu = random.choice([6, 9, 12, 15, 18])
        delta_s = random.choice([3, 6, 9, 12])
        delta_h = random.choice([3, 6])
        if delta_h >= h_cu:
            delta_h = 3
        s_moi = s_cu + delta_s
        h_moi = h_cu - delta_h
        v_cu = (s_cu * h_cu) // 3
        v_moi = (s_moi * h_moi) // 3
        chenh_lech = v_moi - v_cu
        kq_str = str(chenh_lech)

        noidungcauhoi = (
            'Cho hình chóp tam giác đều có chiều cao $h = %s\\text{ cm}$, diện tích đáy $S = %s\\text{ cm}^2$. '
            'Nếu giảm chiều cao đi $%s\\text{ cm}$ và tăng diện tích đáy thêm $%s\\text{ cm}^2$ '
            'thì thể tích hình chóp mới thay đổi so với thể tích ban đầu một lượng bằng bao nhiêu xăng-ti-mét khối? '
            '(Ghi kết quả bằng số âm nếu thể tích giảm, số dương nếu thể tích tăng).\n'
            '\\begin{center}\n'
            '\\begin{tabular}{|c|c|c|}\n'
            '\\hline\n'
            '\\textbf{Trạng thái} & \\textbf{Diện tích đáy ($\\text{cm}^2$)} & \\textbf{Chiều cao ($\\text{cm}$)} \\\\ \n'
            '\\hline\n'
            'Ban đầu & $%s$ & $%s$ \\\\ \n'
            '\\hline\n'
            'Sau khi thay đổi & $%s$ & $%s$ \\\\ \n'
            '\\hline\n'
            '\\end{tabular}\n'
            '\\end{center}'
            % (h_cu, s_cu, delta_h, delta_s, s_cu, h_cu, s_moi, h_moi)
        )

        loigiai = (
            'Thể tích của hình chóp tam giác đều ban đầu là:\\\\'
            '$V_{\\text{ban đầu}} = \\dfrac{1}{3} \\cdot %s \\cdot %s = %s\\text{ (cm}^3\\text{)}$.\\\\'
            'Sau khi tăng diện tích đáy thêm $%s\\text{ cm}^2$ thì diện tích đáy mới là: $S_{\\text{mới}} = %s + %s = %s\\text{ (cm}^2\\text{)}$.\\\\'
            'Sau khi giảm chiều cao đi $%s\\text{ cm}$ thì chiều cao mới là: $h_{\\text{mới}} = %s - %s = %s\\text{ (cm)}$.\\\\'
            'Thể tích của hình chóp tam giác đều mới là:\\\\'
            '$V_{\\text{mới}} = \\dfrac{1}{3} \\cdot %s \\cdot %s = %s\\text{ (cm}^3\\text{)}$.\\\\'
            'Độ thay đổi thể tích của hình chóp mới so với ban đầu là:\\\\'
            '$V_{\\text{mới}} - V_{\\text{ban đầu}} = %s - %s = %s\\text{ (cm}^3\\text{)}$.'
            % (s_cu, h_cu, v_cu, delta_s, s_cu, delta_s, s_moi, delta_h, h_cu, delta_h, h_moi, s_moi, h_moi, v_moi, v_moi, v_cu, kq_str)
        )

        dapan = '\\shortans[0]{$%s$}\n' % kq_str

    content = (
        '\\begin{minipage}{\\textwidth} \n'
        '\\begin{ex}\n' + str(noidungcauhoi) + str(dapan) +
        '\\loigiai{ \n' + str(loigiai) + '}\n'
        '\\end{ex}\n \\end{minipage} \n\n'
    )
    return content
