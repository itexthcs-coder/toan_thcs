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

def bt_dang2_p3_b4_c3_hh7(self):
    # Dạng 2: Vận dụng định lí góc tạo bởi hai tia phân giác của hai góc kề bù và tia đối
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        hieu = random.choice([20, 30, 40, 50, 60, 70, 80])
        xoy = (180 + hieu) // 2
        yoz = 180 - xoy
        moy = xoy // 2
        yon = yoz // 2
        mon = moy + yon
        ton = 180 - mon
        kq_str = str(ton)

        hinh_ve = (
            "\\begin{center}\n"
            "\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n"
            "\\coordinate (O) at (0,0);\n"
            "\\coordinate (X) at (-3,0);\n"
            "\\coordinate (Z) at (3,0);\n"
            "\\coordinate (Y) at (1.2,2.4);\n"
            "\\coordinate (M) at (-1.4,2.2);\n"
            "\\coordinate (N) at (2.4,1.3);\n"
            "\\coordinate (T) at (1.4,-2.2);\n"
            "\\draw[line width=1pt] (X)--(Z);\n"
            "\\draw[line width=1pt] (O)--(Y) node[above] {$y$};\n"
            "\\draw[line width=1pt] (M)--(T) node[below right] {$t$};\n"
            "\\draw[line width=1pt] (O)--(N) node[right] {$n$};\n"
            "\\fill (O) circle (1pt) node[below left] {$O$};\n"
            "\\node[left] at (X) {$x$};\n"
            "\\node[right] at (Z) {$z$};\n"
            "\\node[above left] at (M) {$m$};\n"
            "\\end{tikzpicture}\n"
            "\\end{center}"
        )

        noidungcauhoi = (
            "Cho hai góc kề bù $\\widehat{xOy}$ và $\\widehat{yOz}$ sao cho $\\widehat{xOy} - \\widehat{yOz} = %s^\\circ$. "
            "Vẽ tia phân giác $Om$ của $\\widehat{xOy}$ và tia phân giác $On$ của $\\widehat{yOz}$. "
            "Gọi $Ot$ là tia đối của tia $Om$. Tính số đo góc $\\widehat{tOn}$ (theo đơn vị độ).\n%s"
            % (hieu, hinh_ve)
        )

        loigiai = (
            "Vì $\\widehat{xOy}$ và $\\widehat{yOz}$ là hai góc kề bù nên $\\widehat{xOy} + \\widehat{yOz} = 180^\\circ$.\\\\*"
            "Mặt khác $\\widehat{xOy} - \\widehat{yOz} = %s^\\circ$ nên ta tính được:\\\\*"
            "$\\widehat{xOy} = \\dfrac{180^\\circ + %s^\\circ}{2} = %s^\\circ$ và $\\widehat{yOz} = 180^\\circ - %s^\\circ = %s^\\circ$.\\\\*"
            "Theo định lí về góc tạo bởi hai tia phân giác của hai góc kề bù, ta có:\\\\*"
            "$\\widehat{mOn} = \\widehat{mOy} + \\widehat{yOn} = \\dfrac{1}{2}\\widehat{xOy} + \\dfrac{1}{2}\\widehat{yOz} = %s^\\circ + %s^\\circ = %s^\\circ$.\\\\*"
            "Vì $Ot$ là tia đối của tia $Om$ nên hai góc $\\widehat{mOn}$ và $\\widehat{tOn}$ kề bù.\\\\*"
            "Suy ra $\\widehat{tOn} = 180^\\circ - \\widehat{mOn} = 180^\\circ - %s^\\circ = %s^\\circ$.\\\\*"
            "Vậy số đo góc $\\widehat{tOn}$ bằng $%s^\\circ$."
            % (hieu, hieu, xoy, xoy, yoz, moy, yon, mon, mon, ton, kq_str)
        )

        dapan = '\\shortans[0]{$%s$}\n' % (str(kq_str))

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n' +
               str(dapan) +
               '\\loigiai{\n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
