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

def bt_dang5_p4_b1_c4_hh7(self):
    # Dạng 5: Chứng minh hệ thức tổng quát về góc tạo bởi hai tia phân giác trong tam giác
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        vertices = random.choice([('A', 'B', 'C', 'O'), ('M', 'N', 'P', 'I'), ('D', 'E', 'F', 'K')])
        v1, v2, v3, vo = vertices
        param = random.choice(['\\alpha', 'm', 'x'])

        tikz = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (B) at (0,0);\n'
            '\\coordinate (C) at (4.6,0);\n'
            '\\coordinate (A) at (1.7,2.8);\n'
            '\\coordinate (O) at (2.0,1.0);\n'
            '\\draw[line width=1pt] (A)--(B)--(C)--cycle (B)--(O)--(C);\n'
            '\\fill (A) circle (1pt) node[above] {$%s$};\n'
            '\\fill (B) circle (1pt) node[left] {$%s$};\n'
            '\\fill (C) circle (1pt) node[right] {$%s$};\n'
            '\\fill (O) circle (1pt) node[above] {$%s$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
            % (v1, v2, v3, vo)
        )

        noidungcauhoi = (
            'Cho tam giác $%s%s%s$ có $\\widehat{%s} = %s$. Hai tia phân giác của góc $%s$ và góc $%s$ cắt nhau tại $%s$. Chứng minh rằng $\\widehat{%s%s%s} = 90^\\circ + \\dfrac{%s}{2}$.\\\n%s'
            % (v1, v2, v3, v1, param, v2, v3, vo, v2, vo, v3, param, tikz)
        )

        loigiai = (
            'Xét tam giác $%s%s%s$, theo định lí tổng ba góc trong một tam giác ta có:\\\n'
            '$\\widehat{%s} + \\widehat{%s%s%s} + \\widehat{%s%s%s} = 180^\\circ$\\\n'
            '$\\Rightarrow \\widehat{%s%s%s} + \\widehat{%s%s%s} = 180^\\circ - \\widehat{%s} = 180^\\circ - %s$.\\\n'
            'Vì $%s%s$ và $%s%s$ lần lượt là các tia phân giác của góc $%s$ và góc $%s$ nên:\\\n'
            '$\\widehat{%s%s%s} = \\dfrac{\\widehat{%s%s%s}}{2}$ và $\\widehat{%s%s%s} = \\dfrac{\\widehat{%s%s%s}}{2}$.\\\n'
            'Suy ra:\\\n'
            '$\\widehat{%s%s%s} + \\widehat{%s%s%s} = \\dfrac{\\widehat{%s%s%s} + \\widehat{%s%s%s}}{2} = \\dfrac{180^\\circ - %s}{2} = 90^\\circ - \\dfrac{%s}{2}$.\\\n'
            'Xét tam giác $%s%s%s$, ta có:\\\n'
            '$\\widehat{%s%s%s} = 180^\\circ - (\\widehat{%s%s%s} + \\widehat{%s%s%s}) = 180^\\circ - \\left(90^\\circ - \\dfrac{%s}{2}\\right) = 90^\\circ + \\dfrac{%s}{2}$ (điều phải chứng minh).'
            % (v1, v2, v3,
               v1, v1, v2, v3, v1, v3, v2,
               v1, v2, v3, v1, v3, v2, v1, param,
               v2, vo, v3, vo, v2, v3,
               vo, v2, v3, v1, v2, v3, vo, v3, v2, v1, v3, v2,
               vo, v2, v3, vo, v3, v2, v1, v2, v3, v1, v3, v2, param, param,
               v2, vo, v3,
               v2, vo, v3, vo, v2, v3, vo, v3, v2, param, param)
        )

    content = (
        '\\begin{minipage}{\\textwidth}\n'
        '\\begin{ex}\n' +
        str(noidungcauhoi) +
        '\n\\loigiai{\n' +
        str(loigiai) +
        '\n}\n'
        '\\end{ex}\n'
        '\\end{minipage}\n\n'
    )
    return content
