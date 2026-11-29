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


def bt_dang20_p3_b1_c10_hh8(self):
    # Dạng 20: Bài toán thực tế tính thể tích chất lỏng trong cốc đong dạng hình chóp tam giác đều
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        tu, mau = random.choice([(1, 2), (1, 3), (2, 3), (3, 4), (2, 5), (3, 5), (4, 5)])
        mau_mu_3 = mau ** 3
        tu_mu_3 = tu ** 3
        he_so_v = random.randint(2, 12)
        v_coc = mau_mu_3 * he_so_v
        v_nuoc = tu_mu_3 * he_so_v
        kq_str = str(v_nuoc)

        noidungcauhoi = (
            'Một chiếc cốc đong hóa chất trong phòng thí nghiệm có dạng hình chóp tam giác đều (đỉnh quay xuống dưới) '
            'có dung tích tối đa là $%s\\text{ ml}$ (như hình vẽ). '
            'Khi người ta rót dung dịch vào cốc sao cho chiều cao của cột chất lỏng bằng $\\dfrac{%s}{%s}$ chiều cao của cốc '
            'thì thể tích dung dịch trong cốc bằng bao nhiêu mi-li-lít?\n'
            '\\begin{center}\n'
            '       \\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '        \\coordinate (A) at (0,3.6);\n'
            '        \\coordinate (B) at (2.2,2.2);\n'
            '        \\coordinate (C) at (5.2,3.6);\n'
            '        \\coordinate (S) at (2.5,0);\n'
            '        \\coordinate (A1) at ($(S)!0.65!(A)$);\n'
            '        \\coordinate (B1) at ($(S)!0.65!(B)$);\n'
            '        \\coordinate (C1) at ($(S)!0.65!(C)$);\n'
            '        \\draw[line width=1pt] (A)--(B)--(C)--cycle (S)--(A) (S)--(B) (S)--(C) (A1)--(B1)--(C1);\n'
            '        \\draw[line width=1pt, dashed] (A1)--(C1);\n'
            '        \\fill (A) circle (1pt) node[left] {$A$};\n'
            '        \\fill (B) circle (1pt) node[above] {$B$};\n'
            '        \\fill (C) circle (1pt) node[right] {$C$};\n'
            '        \\fill (S) circle (1pt) node[below] {$S$};\n'
            '        \\fill (A1) circle (1pt) node[left] {$A_1$};\n'
            '        \\fill (B1) circle (1pt) node[above left] {$B_1$};\n'
            '        \\fill (C1) circle (1pt) node[right] {$C_1$};\n'
            '       \\end{tikzpicture}\n'
            '        \\end{center}'
            % (v_coc, tu, mau)
        )

        loigiai = (
            'Phần chất lỏng trong cốc tạo thành một hình chóp tam giác đều $S.A_1B_1C_1$ có chiều cao bằng $\\dfrac{%s}{%s}$ chiều cao của chiếc cốc $S.ABC$.\\\\'
            'Do mặt thoáng chất lỏng song song với miệng cốc nên tam giác đều $A_1B_1C_1$ có cạnh bằng $\\dfrac{%s}{%s}$ cạnh tam giác đều $ABC$, '
            'suy ra diện tích đáy của khối chất lỏng bằng $\\left(\\dfrac{%s}{%s}\\right)^2 = \\dfrac{%s}{%s}$ diện tích miệng cốc.\\\\'
            'Vì thể tích hình chóp tỉ lệ thuận với tích của diện tích đáy và chiều cao nên tỉ số thể tích giữa phần chất lỏng và dung tích chiếc cốc là:\\\\'
            '$\\dfrac{V_{\\text{dung dịch}}}{V_{\\text{cốc}}} = \\dfrac{%s}{%s} \\cdot \\dfrac{%s}{%s} = \\left(\\dfrac{%s}{%s}\\right)^3 = \\dfrac{%s}{%s}$.\\\\'
            'Vậy thể tích dung dịch có trong cốc là:\\\\'
            '$V_{\\text{dung dịch}} = %s \\cdot \\dfrac{%s}{%s} = %s\\text{ (ml)}$.'
            % (tu, mau, tu, mau, tu, mau, tu**2, mau**2, tu**2, mau**2, tu, mau, tu, mau, tu_mu_3, mau_mu_3, v_coc, tu_mu_3, mau_mu_3, kq_str)
        )

        dapan = '\\shortans[0]{$%s$}\n' % kq_str

    content = (
        '\\begin{minipage}{\\textwidth} \n'
        '\\begin{ex}\n' + str(noidungcauhoi) + str(dapan) +
        '\\loigiai{ \n' + str(loigiai) + '}\n'
        '\\end{ex}\n \\end{minipage} \n\n'
    )
    return content
