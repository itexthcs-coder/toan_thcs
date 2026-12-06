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

def bt_dang11_p4_b1_c4_hh7(self):
    # Dạng 11: Tính số đo góc tạo bởi hai tia phân giác của hai góc ngoài của tam giác
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        gA = random.choice([40, 50, 60, 70, 80, 90, 100])
        sumBC = 180 - gA
        sum_ext = 180 + gA
        half_ext = sum_ext // 2
        gBKC = 180 - half_ext

        tikz = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (A) at (1.8,2.6);\n'
            '\\coordinate (B) at (0.8,1.2);\n'
            '\\coordinate (C) at (2.8,1.2);\n'
            '\\coordinate (X) at (-0.2,-0.2);\n'
            '\\coordinate (Y) at (3.8,-0.2);\n'
            '\\coordinate (K) at (1.8,-0.6);\n'
            '\\draw[line width=1pt] (A)--(B)--(C)--cycle (B)--(X) (C)--(Y) (B)--(K)--(C);\n'
            '\\fill (A) circle (1pt) node[above] {$A$};\n'
            '\\fill (B) circle (1pt) node[left] {$B$};\n'
            '\\fill (C) circle (1pt) node[right] {$C$};\n'
            '\\fill (X) circle (1pt) node[left] {$x$};\n'
            '\\fill (Y) circle (1pt) node[right] {$y$};\n'
            '\\fill (K) circle (1pt) node[below] {$K$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )

        noidungcauhoi = (
            'Cho tam giác $ABC$ có $\\widehat{A} = %s^\\circ$. Hai tia phân giác của hai góc ngoài tại đỉnh $B$ và đỉnh $C$ cắt nhau tại $K$. Tính số đo góc $\\widehat{BKC}$.\\\n%s'
            % (gA, tikz)
        )

        loigiai = (
            'Gọi $Bx$ là tia đối của tia $BA$ và $Cy$ là tia đối của tia $CA$.\\\n'
            'Xét tam giác $ABC$, ta có: $\\widehat{ABC} + \\widehat{ACB} = 180^\\circ - \\widehat{A} = 180^\\circ - %s^\\circ = %s^\\circ$.\\\n'
            'Vì góc $\\widehat{CBx}$ kề bù với góc $\\widehat{ABC}$ và góc $\\widehat{BCy}$ kề bù với góc $\\widehat{ACB}$ nên:\\\n'
            '$\\widehat{CBx} + \\widehat{BCy} = (180^\\circ - \\widehat{ABC}) + (180^\\circ - \\widehat{ACB}) = 360^\\circ - (\\widehat{ABC} + \\widehat{ACB}) = 360^\\circ - %s^\\circ = %s^\\circ$.\\\n'
            'Vì $BK$ và $CK$ lần lượt là tia phân giác của góc $\\widehat{CBx}$ và góc $\\widehat{BCy}$ nên:\\\n'
            '$\\widehat{KBC} + \\widehat{KCB} = \\dfrac{\\widehat{CBx} + \\widehat{BCy}}{2} = \\dfrac{%s^\\circ}{2} = %s^\\circ$.\\\n'
            'Xét tam giác $BKC$, ta có:\\\n'
            '$\\widehat{BKC} = 180^\\circ - (\\widehat{KBC} + \\widehat{KCB}) = 180^\\circ - %s^\\circ = %s^\\circ$.'
            % (gA, sumBC, sumBC, sum_ext, sum_ext, half_ext, half_ext, gBKC)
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
