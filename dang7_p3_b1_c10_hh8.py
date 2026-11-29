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


def bt_dang7_p3_b1_c10_hh8(self):
    # Dạng 7: Sự thay đổi thể tích của hình chóp tam giác đều khi tăng cạnh đáy lên k lần và giữ nguyên chiều cao
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        k = random.randint(2, 12)
        he_so = k ** 2
        kq_str = str(he_so)

        noidungcauhoi = (
            'Nếu tăng độ dài cạnh đáy của một hình chóp tam giác đều lên $%s$ lần và giữ nguyên chiều cao của nó '
            'thì thể tích của hình chóp mới gấp mấy lần thể tích hình chóp ban đầu?\n'
            '\\begin{center}\n'
            '       \\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '        \\coordinate (A) at (0,0);\n'
            '        \\coordinate (B) at (2.2,-1.4);\n'
            '        \\coordinate (C) at (5.2,0);\n'
            '        \\coordinate (H) at ($(A)!0.5!(B)$);\n'
            '        \\coordinate (M) at ($(B)!0.5!(C)$);\n'
            '        \\coordinate (O) at (intersection of C--H and A--M);\n'
            '        \\coordinate (S) at ($(O)+(0,3.8)$);\n'
            '        \\draw[line width=1pt] (S)--(A) (S)--(B) (S)--(C) (A)--(B)--(C) (S)--(H);\n'
            '        \\draw[line width=1pt, dashed] (A)--(C) (C)--(H) (S)--(O) (O)--(H);\n'
            '        \\fill (A) circle (1pt) node[left] {$A$};\n'
            '        \\fill (B) circle (1pt) node[below] {$B$};\n'
            '        \\fill (C) circle (1pt) node[right] {$C$};\n'
            '        \\fill (S) circle (1pt) node[above] {$S$};\n'
            '        \\fill (H) circle (1pt) node[below left] {$H$};\n'
            '        \\fill (O) circle (1pt) node[below right] {$O$};\n'
            '       \\end{tikzpicture}\n'
            '        \\end{center}'
            % (k)
        )

        loigiai = (
            'Gọi độ dài cạnh đáy và chiều cao của hình chóp tam giác đều ban đầu lần lượt là $a$ và $h$ ($a > 0, h > 0$).\\\\'
            'Khi tăng độ dài cạnh đáy lên $%s$ lần thì cạnh đáy mới là $a\\text{\'} = %sa$.\\\\'
            'Vì mặt đáy là tam giác đều nên khi cạnh đáy tăng lên $%s$ lần thì chiều cao của tam giác đáy cũng tăng lên $%s$ lần, '
            'do đó diện tích mặt đáy mới tăng lên $%s \\cdot %s = %s$ lần so với diện tích mặt đáy ban đầu ($S\\text{\'} = %s S$).\\\\'
            'Mặt khác, chiều cao của hình chóp được giữ nguyên ($h\\text{\'} = h$) nên thể tích hình chóp mới là:\\\\'
            '$V\\text{\'} = \\dfrac{1}{3} S\\text{\'} \\cdot h\\text{\'} = \\dfrac{1}{3} (%s S) \\cdot h = %s \\left(\\dfrac{1}{3} S \\cdot h\\right) = %s V$.\\\\'
            'Vậy thể tích của hình chóp mới gấp $%s$ lần thể tích hình chóp ban đầu.'
            % (k, k, k, k, k, k, he_so, he_so, he_so, he_so, he_so, kq_str)
        )

        dapan = '\\shortans[0]{$%s$}\n' % kq_str

    content = (
        '\\begin{minipage}{\\textwidth} \n'
        '\\begin{ex}\n' + str(noidungcauhoi) + str(dapan) +
        '\\loigiai{ \n' + str(loigiai) + '}\n'
        '\\end{ex}\n \\end{minipage} \n\n'
    )
    return content
