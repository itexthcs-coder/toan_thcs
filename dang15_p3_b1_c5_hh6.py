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

def bt_dang15_p3_b1_c5_hh6(self):
    # Dạng 15: Hai hình chữ nhật giống nhau chồng vuông góc theo hai trục đối xứng chung tâm (TikZ)
    a_x2 = random.choice([5, 7, 9, 11, 13, 15, 17, 19])  # a = 2.5, 3.5, ..., 9.5
    a_dec = Decimal(a_x2) / Decimal(2)
    b = random.choice([1, 2])
    while Decimal(b) >= a_dec:
        b = 1
    cv_tong = 2 * a_x2  # 4 * a

    def fmt(d):
        st = format(d.normalize(), 'f')
        if '.' in st:
            st = st.rstrip('0').rstrip('.')
        return st.replace('.', ',')

    a_str = fmt(a_dec)
    kq_str = a_str

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.8, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\fill[black!15] (-0.6,2.0)--(0.6,2.0)--(0.6,0.6)--(2.0,0.6)--(2.0,-0.6)--(0.6,-0.6)--(0.6,-2.0)--(-0.6,-2.0)--(-0.6,-0.6)--(-2.0,-0.6)--(-2.0,0.6)--(-0.6,0.6)--cycle;\n'
        '\\draw[line width=1pt] (-0.6,2.0)--(0.6,2.0)--(0.6,0.6)--(2.0,0.6)--(2.0,-0.6)--(0.6,-0.6)--(0.6,-2.0)--(-0.6,-2.0)--(-0.6,-0.6)--(-2.0,-0.6)--(-2.0,0.6)--(-0.6,0.6)--cycle;\n'
        '\\draw[line width=0.8pt, dashed] (-0.6,-0.6) rectangle (0.6,0.6);\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    noidungcauhoi = (
        'Đặt hai tấm bìa hình chữ nhật bằng nhau có chiều dài $a\\text{ cm}$ và chiều rộng $%s\\text{ cm}$ ($a > %s$) chồng lên nhau sao cho hai trục đối xứng của hai hình trùng nhau từng đôi một (tạo thành hình chữ thập có $4$ trục đối xứng như hình vẽ). Biết chu vi đường viền ngoài của hình chữ thập thu được bằng $%s\\text{ cm}$. Độ dài $a$ bằng bao nhiêu xăng-ti-mét?\n%s'
        % (b, b, cv_tong, tikz)
    )

    dapan = '\\shortans[0]{$%s$}\n' % (str(kq_str))

    loigiai = (
        'Phần giao nhau ở chính giữa là một hình vuông cạnh $%s\\text{ cm}$.\\\\'
        'Khi chiếu các cạnh lồi ra theo chiều ngang và chiều dọc, bốn đầu nhánh có chiều dài là $4 \\cdot %s$ và tám đoạn nhô ra có tổng chiều dài bằng $4(a - %s)$.\\\\'
        'Do đó chu vi đường viền ngoài của hình chữ thập bằng: $4 \\cdot %s + 4(a - %s) = 4a\\text{ (cm)}$.\\\\'
        'Theo đề bài, $4a = %s$, suy ra $a = %s : 4 = %s\\text{ (cm)}$.\\\\'
        'Vậy đáp án là $%s$.'
        % (b, b, b, b, b, cv_tong, cv_tong, kq_str, kq_str)
    )

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + str(dapan) +
               '\\loigiai{ \n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
