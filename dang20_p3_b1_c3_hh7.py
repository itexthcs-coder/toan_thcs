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

def bt_dang20_p3_b1_c3_hh7(self):
    # Dạng 20: Gương phẳng phản xạ ánh sáng
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        goc_guong_int = random.choice([25, 30, 32, 35, 40, 42, 45, 50, 55, 60])
        add_half = random.choice([0, 5])
        if add_half == 5:
            goc_guong = Decimal(str(goc_guong_int)) + Decimal('0.5')
        else:
            goc_guong = Decimal(str(goc_guong_int))
        goc_toi = Decimal('90') - goc_guong
        goc_SIR = Decimal('2') * goc_toi
        goc_guong_str = str(goc_guong).replace('.', ',')
        goc_toi_str = str(goc_toi).replace('.', ',')
        kq_str = str(int(goc_SIR))

        tikz = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (I) at (0,0);\n'
            '\\coordinate (x) at (-2.3,0);\n'
            '\\coordinate (y) at (2.3,0);\n'
            '\\coordinate (N) at (0,2.1);\n'
            '\\coordinate (S) at (-1.5,1.6);\n'
            '\\coordinate (R) at (1.5,1.6);\n'
            '\\draw[line width=1pt] (x)--(y) (S)--(I) (I)--(R);\n'
            '\\draw[line width=1pt, dashed] (I)--(N);\n'
            '\\fill (I) circle (1pt) node[below] {$I$};\n'
            '\\node[left] at (x) {$x$};\n'
            '\\node[right] at (y) {$y$};\n'
            '\\node[above] at (N) {$N$};\n'
            '\\node[above left] at (S) {$S$};\n'
            '\\node[above right] at (R) {$R$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )

        noidungcauhoi = (
            'Theo định luật phản xạ ánh sáng, pháp tuyến $IN$ tại điểm tới $I$ của một gương phẳng là tia phân giác của góc hợp bởi tia tới $SI$ và tia phản xạ $IR$, '
            'đồng thời pháp tuyến $IN$ vuông góc với mặt gương $xy$. Biết tia tới $SI$ hợp với mặt gương một góc $\\widehat{SIx} = %s^\\circ$. '
            'Tính số đo góc tạo bởi tia tới $SI$ và tia phản xạ $IR$ (đơn vị: độ).\\\n%s'
            % (goc_guong_str, tikz)
        )

        loigiai = (
            'Vì pháp tuyến $IN \\perp Ix$ nên $\\widehat{NIx} = 90^\\circ$.\\\\\n'
            'Tia $IS$ nằm trong góc $\\widehat{NIx}$ nên góc tới là: $\\widehat{SIN} = 90^\\circ - %s^\\circ = %s^\\circ$.\\\\\n'
            'Vì $IN$ là tia phân giác của góc $\\widehat{SIR}$ nên số đo góc tạo bởi tia tới $SI$ và tia phản xạ $IR$ là: '
            '$\\widehat{SIR} = 2 \\cdot \\widehat{SIN} = 2 \\cdot %s^\\circ = %s^\\circ$.'
            % (goc_guong_str, goc_toi_str, goc_toi_str, kq_str)
        )
    # Đáp án
    dapan = '\n\\shortans[0]{$%s$}\n' % (str(kq_str))

    # Xuất câu hỏi trả lời ngắn
    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + str(dapan) +
               '\\loigiai{ \n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
