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

def bt_dang20_p4_b4_c4_hh7(self):
    # Dạng 20: Thực tế - Định vị trạm phát sóng cách đều hai tuyến đường
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        oa = random.randint(250, 500)
        ma = random.randint(120, 240)

        hinh_ve = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (O) at (0,0);\n'
            '\\coordinate (A) at (3.6,0);\n'
            '\\coordinate (B) at (2.76,2.31);\n'
            '\\coordinate (M) at (3.6,1.31);\n'
            '\\draw[line width=1pt] (O)--(5.5,0) node[below] {$x$};\n'
            '\\draw[line width=1pt] (O)--(4.2,3.52) node[above left] {$y$};\n'
            '\\draw[line width=1pt, dashed] (O)--(4.8,1.75) node[right] {$z$};\n'
            '\\draw[line width=1pt] (M)--(A) (M)--(B);\n'
            '\\fill (O) circle (1pt) node[below left] {$O$};\n'
            '\\fill (A) circle (1pt) node[below] {$A$};\n'
            '\\fill (B) circle (1pt) node[above left] {$B$};\n'
            '\\fill (M) circle (1pt) node[above right] {$M$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )

        noidungcauhoi = (
            'Tại một khu đô thị, hai đại lộ lớn $Ox$ và $Oy$ giao nhau tại ngã tư $O$ tạo thành một góc nhọn. '
            'Ban quản lí muốn đặt một trạm phát sóng 5G tại vị trí $M$ nằm bên trong góc tạo bởi hai đại lộ sao cho khoảng cách từ trạm $M$ đến đại lộ $Ox$ (đoạn $MA \\perp Ox$) bằng khoảng cách từ trạm $M$ đến đại lộ $Oy$ (đoạn $MB \\perp Oy$).\\* '
            'a) Chứng minh rằng trạm phát sóng $M$ bắt buộc phải nằm trên tia phân giác $Oz$ của góc $xOy$.\\* '
            'b) Biết khoảng cách từ ngã tư $O$ đến chân đường vuông góc $A$ trên đại lộ $Ox$ là $OA = %s\\text{ m}$ và khoảng cách từ trạm $M$ đến đại lộ $Ox$ là $MA = %s\\text{ m}$. Tính tổng khoảng cách $OB + MB$.'
            '%s'
            % (oa, ma, hinh_ve)
        )

        loigiai = (
            '\\begin{center}\n'
            '\\begin{tabular}{|c|c|c|}\n'
            '\\hline\n'
            '\\textbf{Thông số kĩ thuật} & \\textbf{Đại lộ $Ox$} & \\textbf{Đại lộ $Oy$} \\\\ \n'
            '\\hline\n'
            'Khoảng cách từ ngã tư $O$ tới chân vuông góc & $OA = %s\\text{ m}$ & $OB = %s\\text{ m}$ \\\\ \n'
            '\\hline\n'
            'Khoảng cách từ trạm $M$ tới đại lộ & $MA = %s\\text{ m}$ & $MB = %s\\text{ m}$ \\\\ \n'
            '\\hline\n'
            '\\end{tabular}\n'
            '\\end{center}\\* '
            '\\begin{enumEX}[a)]{1}\n'
            '\\item Xét hai tam giác vuông $\\Delta OAM$ (vuông tại $A$) và $\\Delta OBM$ (vuông tại $B$), ta có:\\* '
            '$OM$ là cạnh huyền chung;\\* '
            '$MA = MB$ (theo giả thiết).\\* '
            'Vậy $\\Delta OAM = \\Delta OBM$ (cạnh huyền -- cạnh góc vuông).\\* '
            'Suy ra $\\widehat{AOM} = \\widehat{BOM}$ (hai góc tương ứng), do đó tia $OM$ là tia phân giác $Oz$ của góc $xOy$. Vậy trạm $M$ bắt buộc phải nằm trên tia phân giác $Oz$.\n'
            '\\item Từ $\\Delta OAM = \\Delta OBM$, ta suy ra $OB = OA = %s\\text{ m}$ và $MB = MA = %s\\text{ m}$ (các cạnh tương ứng).\\* '
            'Vậy tổng khoảng cách $OB + MB = %s + %s = %s\\text{ (m)}$.\n'
            '\\end{enumEX}'
            % (oa, oa, ma, ma, oa, ma, oa, ma, oa + ma)
        )

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n' +
               '\\loigiai{\n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
