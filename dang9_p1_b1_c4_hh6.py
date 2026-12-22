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

def bt_dang9_p1_b1_c4_hh6(self):
    # Dạng 9: Nhận biết quy trình vẽ tam giác đều và hình vuông bằng thước và ê ke
    dang = random.choice(['ve_tgd', 've_hv'])
    a = random.randint(2, 7)

    if dang == 've_tgd':
        ten = random.choice(['ABC', 'MNP', 'DEF'])
        d1, d2, d3 = ten[0], ten[1], ten[2]
        da = 'Góc $60^\\circ$ để vẽ $\\widehat{%s%sx} = 60^\\circ$ và $\\widehat{%s%sy} = 60^\\circ$' % (d2, d1, d1, d2)
        s = [
            'Góc $90^\\circ$ để vẽ $\\widehat{%s%sx} = 90^\\circ$ và $\\widehat{%s%sy} = 90^\\circ$' % (d2, d1, d1, d2),
            'Góc $45^\\circ$ để vẽ $\\widehat{%s%sx} = 45^\\circ$ và $\\widehat{%s%sy} = 45^\\circ$' % (d2, d1, d1, d2),
            'Góc $120^\\circ$ để vẽ $\\widehat{%s%sx} = 120^\\circ$ và $\\widehat{%s%sy} = 120^\\circ$' % (d2, d1, d1, d2),
            'Góc $30^\\circ$ để vẽ $\\widehat{%s%sx} = 30^\\circ$ và $\\widehat{%s%sy} = 30^\\circ$' % (d2, d1, d1, d2)
        ]
        das1, das2, das3 = random.sample(s, 3)
        noidungcauhoi = (
            'Để vẽ tam giác đều $%s$ có cạnh $%s%s = %s\\text{ cm}$ bằng thước thẳng và ê ke, sau khi vẽ đoạn thẳng $%s%s = %s\\text{ cm}$, ta cần sử dụng góc nào của ê ke?'
            % (ten, d1, d2, a, d1, d2, a)
        )
        loigiai = (
            'Theo các bước vẽ tam giác đều $%s$ cạnh $%s\\text{ cm}$: sau khi vẽ $%s%s = %s\\text{ cm}$, ta dùng ê ke có góc $60^\\circ$ để vẽ $\\widehat{%s%sx} = 60^\\circ$ và $\\widehat{%s%sy} = 60^\\circ$; hai tia $%sx$ và $%sy$ cắt nhau tại $%s$.'
            % (ten, a, d1, d2, a, d2, d1, d1, d2, d1, d2, d3)
        )
    else:
        ten = random.choice(['ABCD', 'MNPQ'])
        d1, d2, d3, d4 = ten[0], ten[1], ten[2], ten[3]
        da = 'Đường thẳng vuông góc với $%s%s$ tại $%s$ và $%s$, rồi lấy $%s%s = %s%s = %s\\text{ cm}$' % (d1, d2, d1, d2, d1, d4, d2, d3, a)
        s = [
            'Đường thẳng tạo với $%s%s$ góc $60^\\circ$ tại $%s$ và $%s$, rồi lấy $%s%s = %s%s = %s\\text{ cm}$' % (d1, d2, d1, d2, d1, d4, d2, d3, a),
            'Đường thẳng vuông góc với $%s%s$ tại trung điểm của $%s%s$' % (d1, d2, d1, d2),
            'Đường thẳng tạo với $%s%s$ góc $120^\\circ$ tại $%s$ và $%s$, rồi lấy $%s%s = %s%s = %s\\text{ cm}$' % (d1, d2, d1, d2, d1, d4, d2, d3, a),
            'Đường thẳng vuông góc với $%s%s$ tại $%s$ và lấy $%s%s = %s\\text{ cm}$' % (d1, d2, d1, d1, d4, 2 * a)
        ]
        das1, das2, das3 = random.sample(s, 3)
        noidungcauhoi = (
            'Để vẽ hình vuông $%s$ có cạnh $%s\\text{ cm}$ bằng thước thẳng và ê ke, sau khi vẽ đoạn thẳng $%s%s = %s\\text{ cm}$, bước tiếp theo ta vẽ:'
            % (ten, a, d1, d2, a)
        )
        loigiai = (
            'Theo quy trình vẽ hình vuông $%s$ cạnh $%s\\text{ cm}$: sau khi vẽ $%s%s = %s\\text{ cm}$, ta dùng ê ke vẽ đường thẳng vuông góc với $%s%s$ tại $%s$ lấy $%s%s = %s\\text{ cm}$ và vẽ đường thẳng vuông góc với $%s%s$ tại $%s$ lấy $%s%s = %s\\text{ cm}$ (cùng phía), rồi nối $%s$ với $%s$.'
            % (ten, a, d1, d2, a, d1, d2, d1, d1, d4, a, d1, d2, d2, d2, d3, a, d3, d4)
        )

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
