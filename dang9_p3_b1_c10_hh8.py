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


def bt_dang9_p3_b1_c10_hh8(self):
    # Dạng 9: Tính diện tích xung quanh từ dữ kiện hình khai triển của hình chóp tam giác đều
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        bo_pythagore = [(3, 4, 5), (6, 8, 10), (5, 12, 13), (8, 15, 17), (9, 12, 15), (12, 16, 20)]
        nua_a, d, b = random.choice(bo_pythagore)
        a = 2 * nua_a
        chu_vi_day = 3 * a
        chu_vi_mat_ben = a + 2 * b
        p = chu_vi_day // 2
        sxq = p * d
        kq_str = str(sxq)

        noidungcauhoi = (
            'Cho hình khai triển của một hình chóp tam giác đều gồm một tam giác đều ở giữa có chu vi bằng $%s\\text{ cm}$ '
            'và ba tam giác cân ở ba cạnh bên có chu vi mỗi tam giác bằng $%s\\text{ cm}$ (như hình vẽ). '
            'Diện tích xung quanh của hình chóp tam giác đều được gấp thành bằng bao nhiêu xăng-ti-mét vuông?\n'
            '\\begin{center}\n'
            '       \\begin{tikzpicture}[scale=0.85, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '        \\coordinate (A) at (0,0);\n'
            '        \\coordinate (B) at (2.4,0);\n'
            '        \\coordinate (C) at (1.2,2.08);\n'
            '        \\coordinate (S1) at (1.2,-2.2);\n'
            '        \\coordinate (S2) at (-1.3,2.14);\n'
            '        \\coordinate (S3) at (3.7,2.14);\n'
            '        \\draw[line width=1pt] (A)--(B)--(C)--cycle;\n'
            '        \\draw[line width=1pt] (A)--(S1)--(B) (A)--(S2)--(C) (B)--(S3)--(C);\n'
            '        \\fill (A) circle (1pt) node[left] {$A$};\n'
            '        \\fill (B) circle (1pt) node[right] {$B$};\n'
            '        \\fill (C) circle (1pt) node[above] {$C$};\n'
            '        \\fill (S1) circle (1pt) node[below] {$S_1$};\n'
            '        \\fill (S2) circle (1pt) node[left] {$S_2$};\n'
            '        \\fill (S3) circle (1pt) node[right] {$S_3$};\n'
            '       \\end{tikzpicture}\n'
            '        \\end{center}'
            % (chu_vi_day, chu_vi_mat_ben)
        )

        loigiai = (
            'Vì mặt đáy là tam giác đều có chu vi bằng $%s\\text{ cm}$ nên độ dài cạnh đáy của hình chóp là:\\\\'
            '$a = \\dfrac{%s}{3} = %s\\text{ (cm)}$.\\\\'
            'Mỗi mặt bên là tam giác cân có đáy bằng $%s\\text{ cm}$ và chu vi bằng $%s\\text{ cm}$ nên độ dài cạnh bên của hình chóp là:\\\\'
            '$b = \\dfrac{%s - %s}{2} = %s\\text{ (cm)}$.\\\\'
            'Áp dụng định lí Pythagore trong nửa tam giác mặt bên vuông tại chân đường cao, độ dài trung đoạn của hình chóp là:\\\\'
            '$d = \\sqrt{%s^2 - %s^2} = \\sqrt{%s - %s} = %s\\text{ (cm)}$.\\\\'
            'Nửa chu vi mặt đáy là $p = \\dfrac{%s}{2} = %s\\text{ (cm)}$.\\\\'
            'Diện tích xung quanh của hình chóp tam giác đều tạo thành là:\\\\'
            '$S_{xq} = p \\cdot d = %s \\cdot %s = %s\\text{ (cm}^2\\text{)}$.'
            % (chu_vi_day, chu_vi_day, a, a, chu_vi_mat_ben, chu_vi_mat_ben, a, b, b, nua_a, b**2, nua_a**2, d, chu_vi_day, p, p, d, kq_str)
        )

        dapan = '\\shortans[0]{$%s$}\n' % kq_str

    content = (
        '\\begin{minipage}{\\textwidth} \n'
        '\\begin{ex}\n' + str(noidungcauhoi) + str(dapan) +
        '\\loigiai{ \n' + str(loigiai) + '}\n'
        '\\end{ex}\n \\end{minipage} \n\n'
    )
    return content
