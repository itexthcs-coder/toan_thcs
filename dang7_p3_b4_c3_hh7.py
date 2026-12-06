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

def bt_dang7_p3_b4_c3_hh7(self):
    # Dạng 7: Tính số đo góc bằng cách vận dụng tia đối và tia phân giác
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        xoz = random.choice([30, 36, 40, 44, 50, 56, 60])
        yoz = random.choice([70, 80, 90, 100, 110])
        xoy = xoz + yoz
        yot = 180 - yoz
        yom = yot // 2
        xom = xoy - yom
        kq_str = str(xom)

        hinh_ve = (
            "\\begin{center}\n"
            "\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n"
            "\\coordinate (O) at (0,0);\n"
            "\\coordinate (Z) at (-2.5,-1.5);\n"
            "\\coordinate (T) at (2.5,1.5);\n"
            "\\coordinate (X) at (-2.8,0.5);\n"
            "\\coordinate (Y) at (0.3,2.6);\n"
            "\\coordinate (M) at (1.9,2.2);\n"
            "\\draw[line width=1pt] (Z)--(T);\n"
            "\\draw[line width=1pt] (O)--(X) node[left] {$x$};\n"
            "\\draw[line width=1pt] (O)--(Y) node[above] {$y$};\n"
            "\\draw[line width=1pt] (O)--(M) node[above right] {$m$};\n"
            "\\fill (O) circle (1pt) node[below right] {$O$};\n"
            "\\node[below left] at (Z) {$z$};\n"
            "\\node[above right] at (T) {$t$};\n"
            "\\end{tikzpicture}\n"
            "\\end{center}"
        )

        noidungcauhoi = (
            "Cho góc $\\widehat{xOy} = %s^\\circ$. Vẽ tia $Oz$ nằm trong góc $\\widehat{xOy}$ sao cho $\\widehat{xOz} = %s^\\circ$. "
            "Vẽ tia $Ot$ là tia đối của tia $Oz$. Gọi $Om$ là tia phân giác của góc $\\widehat{yOt}$. "
            "Tính số đo góc $\\widehat{xOm}$ (theo đơn vị độ).\n%s"
            % (xoy, xoz, hinh_ve)
        )

        loigiai = (
            "Vì tia $Oz$ nằm trong góc $\\widehat{xOy}$ nên $\\widehat{xOz} + \\widehat{yOz} = \\widehat{xOy}$.\\\\*"
            "Suy ra $\\widehat{yOz} = \\widehat{xOy} - \\widehat{xOz} = %s^\\circ - %s^\\circ = %s^\\circ$.\\\\*"
            "Vì $Ot$ là tia đối của tia $Oz$ nên hai góc $\\widehat{yOz}$ và $\\widehat{yOt}$ kề bù.\\\\*"
            "Do đó $\\widehat{yOt} = 180^\\circ - \\widehat{yOz} = 180^\\circ - %s^\\circ = %s^\\circ$.\\\\*"
            "Vì $Om$ là tia phân giác của góc $\\widehat{yOt}$ nên $\\widehat{yOm} = \\dfrac{1}{2}\\widehat{yOt} = %s^\\circ$.\\\\*"
            "Tia $Om$ nằm trong góc $\\widehat{xOy}$ nên $\\widehat{xOm} = \\widehat{xOy} - \\widehat{yOm} = %s^\\circ - %s^\\circ = %s^\\circ$.\\\\*"
            "Vậy số đo góc $\\widehat{xOm}$ bằng $%s^\\circ$."
            % (xoy, xoz, yoz, yoz, yot, yom, xoy, yom, xom, kq_str)
        )

        dapan = '\\shortans[0]{$%s$}\n' % (str(kq_str))

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n' +
               str(dapan) +
               '\\loigiai{\n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
