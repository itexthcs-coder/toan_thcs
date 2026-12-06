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

def bt_dang2_p3_b2_c4_hh7(self):
    # Dạng 2: Tìm số đo góc kết hợp biểu thức chứa ẩn và tính chất hai tam giác bằng nhau
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        while True:
            x_val = randint(12, 25)
            a1 = randint(2, 4)
            b1 = randint(5, 20)
            g_m = a1 * x_val + b1
            a2 = randint(2, 3)
            b2 = randint(5, 25)
            g_n = a2 * x_val + b2
            g_p = 180 - g_m - g_n
            if 35 <= g_m <= 85 and 35 <= g_n <= 85 and 25 <= g_p <= 95:
                break
        kq_str = str(g_p)

        bang_minh_hoa = (
            '\\begin{center}\n'
            '\\begin{tabular}{|c|c|c|c|}\n'
            '\\hline\n'
            'Tam giác & Góc thứ nhất & Góc thứ hai & Góc thứ ba \\\\ \\hline\n'
            '$\\Delta MNP$ & $\\widehat{M} = %sx + %s^\\circ$ & $\\widehat{N} = %sx + %s^\\circ$ & $\\widehat{P}$ \\\\ \\hline\n'
            '$\\Delta HIK$ & $\\widehat{H} = %s^\\circ$ & $\\widehat{I}$ & $\\widehat{K} = ?$ \\\\ \\hline\n'
            '\\end{tabular}\n'
            '\\end{center}'
        ) % (a1, b1, a2, b2, g_m)

        noidungcauhoi = (
            'Cho $\\Delta MNP = \\Delta HIK$ với số đo các góc được cho trong bảng dưới đây. '
            'Số đo góc $K$ bằng bao nhiêu độ?\n%s'
            % bang_minh_hoa
        )

        dapan = '\\shortans[0]{$%s$}\n' % kq_str

        loigiai = (
            'Vì $\\Delta MNP = \\Delta HIK$ nên các góc tương ứng bằng nhau, ta có $\\widehat{M} = \\widehat{H}$ và $\\widehat{P} = \\widehat{K}$.\\\\*\n'
            'Do $\\widehat{M} = \\widehat{H}$ nên $%sx + %s = %s \\Rightarrow %sx = %s \\Rightarrow x = %s$.\\\\*\n'
            'Suy ra số đo góc $N$ là $\\widehat{N} = %s \\cdot %s + %s = %s^\\circ$.\\\\*\n'
            'Xét $\\Delta MNP$ có tổng ba góc bằng $180^\\circ$, do đó:\\\\*\n'
            '$\\widehat{P} = 180^\\circ - \\widehat{M} - \\widehat{N} = 180^\\circ - %s^\\circ - %s^\\circ = %s^\\circ$.\\\\*\n'
            'Vậy $\\widehat{K} = \\widehat{P} = %s^\\circ$.'
            % (a1, b1, g_m, a1, g_m - b1, x_val, a2, x_val, b2, g_n, g_m, g_n, g_p, g_p)
        )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' +
               str(noidungcauhoi) + str(dapan) +
               '\\loigiai{ \n' +
               str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
