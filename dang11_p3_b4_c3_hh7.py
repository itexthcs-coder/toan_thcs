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

def bt_dang11_p3_b4_c3_hh7(self):
    # Dạng 11: Vận dụng tính chất hai góc đối đỉnh và tổng ba góc trong tam giác vuông
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        xoz = random.randint(25, 75)
        oah = 90 - xoz
        kq_str = str(oah)

        hinh_ve = (
            "\\begin{center}\n"
            "\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n"
            "\\coordinate (O) at (1.5,0);\n"
            "\\coordinate (X) at (0,-1.5);\n"
            "\\coordinate (Y) at (4.5,1.5);\n"
            "\\coordinate (Z) at (0,0);\n"
            "\\coordinate (T) at (5,0);\n"
            "\\coordinate (A) at (3.6,0.9);\n"
            "\\coordinate (H) at (3.6,0);\n"
            "\\draw[line width=1pt] (X)--(Y) node[above right] {$y$};\n"
            "\\draw[line width=1pt] (Z)--(T) node[right] {$t$};\n"
            "\\draw[line width=1pt] (A)--(H);\n"
            "\\draw[line width=1pt] (3.6,0.25)--(3.35,0.25)--(3.35,0);\n"
            "\\fill (O) circle (1pt) node[above left] {$O$};\n"
            "\\fill (A) circle (1pt) node[above] {$A$};\n"
            "\\fill (H) circle (1pt) node[below] {$H$};\n"
            "\\node[below left] at (X) {$x$};\n"
            "\\node[left] at (Z) {$z$};\n"
            "\\end{tikzpicture}\n"
            "\\end{center}"
        )

        noidungcauhoi = (
            "Cho hai đường thẳng $xy$ và $zt$ cắt nhau tại $O$ tạo thành góc $\\widehat{xOz} = %s^\\circ$. "
            "Qua điểm $A$ thuộc tia $Oy$, kẻ đường thẳng $d$ vuông góc với $zt$ tại $H$. "
            "Tính số đo góc $\\widehat{OAH}$ (theo đơn vị độ).\n%s"
            % (xoz, hinh_ve)
        )

        loigiai = (
            "Vì hai đường thẳng $xy$ và $zt$ cắt nhau tại $O$ nên $\\widehat{yOt}$ và $\\widehat{xOz}$ là hai góc đối đỉnh.\\\\*"
            "Theo định lí hai góc đối đỉnh thì bằng nhau, ta có $\\widehat{AOH} = \\widehat{yOt} = \\widehat{xOz} = %s^\\circ$.\\\\*"
            "Xét tam giác $AOH$ vuông tại $H$ ($\\widehat{AHO} = 90^\\circ$), ta có tổng ba góc trong tam giác bằng $180^\\circ$ nên:\\\\*"
            "$\\widehat{OAH} = 180^\\circ - 90^\\circ - \\widehat{AOH} = 90^\\circ - %s^\\circ = %s^\\circ$.\\\\*"
            "Vậy số đo góc $\\widehat{OAH}$ bằng $%s^\\circ$."
            % (xoz, xoz, oah, kq_str)
        )

        dapan = '\\shortans[0]{$%s$}\n' % (str(kq_str))

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n' +
               str(dapan) +
               '\\loigiai{\n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
