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

def bt_dang5_p2_b3_c5_ds7(self):
    # Dạng 5: Dãy số liệu tăng theo tỉ lệ phần trăm cố định qua các ngày
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        k = random.randint(1, 3)
        y1 = 16 * k
        y2 = 20 * k
        y3 = 25 * k
        y4_dec = Decimal(str(y3)) * Decimal('1.25')
        y5_dec = y4_dec * Decimal('1.25')
        y4_str = str(y4_dec).replace('.', ',')
        y4_sai = str(y4_dec + Decimal('2.5')).replace('.', ',')

        noidungcauhoi = (
            'Một biểu đồ đoạn thẳng có $5$ điểm dữ liệu ứng với các ngày $1, 2, 3, 4, 5$. Biết giá trị tại ngày $1$ là $x$, và cứ sang ngày tiếp theo thì giá trị lại tăng thêm $25\\%%$ so với ngày liền trước. Biết giá trị tại ngày $3$ là $%s$.'
            % (y3)
        )

        da1_d = '\\True Giá trị của đại lượng tại ngày $1$ là $%s$' % (y1)
        da1_s = 'Giá trị của đại lượng tại ngày $1$ là $%s$' % (y1 + 4)
        lg1 = 'Tăng thêm $25\\%%$ tức là gấp $1 + 0,25 = 1,25 = \\dfrac{5}{4}$ lần ngày liền trước. Do đó giá trị ngày $3$ bằng $\\left(\\dfrac{5}{4}\\right)^2 x = \\dfrac{25}{16} x = %s \\Rightarrow x = %s$.' % (y3, y1)

        da2_d = '\\True Độ dốc của các đoạn thẳng nối hai điểm liên tiếp từ ngày $1$ đến ngày $5$ tăng dần'
        da2_s = 'Độ dốc của các đoạn thẳng nối hai điểm liên tiếp từ ngày $1$ đến ngày $5$ bằng nhau'
        lg2 = 'Mức tăng tuyệt đối qua từng ngày lần lượt là $%s; %s; %s; %s$ (tăng dần) nên độ dốc của các đoạn thẳng nối hai điểm liên tiếp tăng dần.' % (
            y2 - y1, y3 - y2, str(y4_dec - Decimal(str(y3))).replace('.', ','), str(y5_dec - y4_dec).replace('.', ',')
        )

        da3_d = '\\True Giá trị tại ngày $4$ là $%s$' % (y4_str)
        da3_s = 'Giá trị tại ngày $4$ là $%s$' % (y4_sai)
        lg3 = 'Giá trị tại ngày $4$ là $%s \\cdot 1,25 = %s$.' % (y3, y4_str)

        da4_d = '\\True Tỉ số giữa giá trị ngày $5$ và ngày $1$ là $\\dfrac{625}{256}$'
        da4_s = 'Tỉ số giữa giá trị ngày $5$ và ngày $1$ là $\\dfrac{125}{64}$'
        lg4 = 'Từ ngày $1$ đến ngày $5$ trải qua $4$ lần tăng $25\\%$ nên tỉ số giữa giá trị ngày $5$ và ngày $1$ là $\\left(\\dfrac{5}{4}\\right)^4 = \\dfrac{625}{256}$.'

        def count_true(ans):
            return sum('\\True' in x for x in ans)

        while True:
            c1 = random.choice([da1_d, da1_s])
            c2 = random.choice([da2_d, da2_s])
            c3 = random.choice([da3_d, da3_s])
            c4 = random.choice([da4_d, da4_s])
            if 1 <= count_true([c1, c2, c3, c4]) <= 3:
                break

        comb = list(zip([c1, c2, c3, c4], [lg1, lg2, lg3, lg4]))
        random.shuffle(comb)
        ans_s, sol_s = zip(*comb)

        content = (
            '\\begin{minipage}{\\textwidth}\n'
            '\\begin{ex}\n' + str(noidungcauhoi) + '\n'
            '\\choiceTFn\n'
            '{' + str(ans_s[0]) + '}\n'
            '{' + str(ans_s[1]) + '}\n'
            '{' + str(ans_s[2]) + '}\n'
            '{' + str(ans_s[3]) + '}\n'
            '\\loigiai{\n'
            '\\begin{enumEX}[a)]{1}\n'
            '\\item ' + str(sol_s[0]) + '\n'
            '\\item ' + str(sol_s[1]) + '\n'
            '\\item ' + str(sol_s[2]) + '\n'
            '\\item ' + str(sol_s[3]) + '\n'
            '\\end{enumEX}}\n'
            '\\end{ex}\n\\end{minipage}\n\n'
        )
        return content
