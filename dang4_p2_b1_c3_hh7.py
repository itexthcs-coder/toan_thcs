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

def bt_dang4_p2_b1_c3_hh7(self):
    # Dạng 4: Phân biệt hai góc bù nhau và hai góc kề bù trên cùng nửa mặt phẳng
    lisdang = ['1']
    dang = random.choice(lisdang)
    
    if dang == '1':
        g1 = random.choice([35, 40, 45, 50, 55, 60, 65])
        g2 = 180 - g1
        hieu = g2 - g1
        
        hinh_ve = (
            "\\begin{center}\n"
            "\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n"
            "\\coordinate (O) at (0,0);\n"
            "\\coordinate (X) at (2.6,0);\n"
            "\\coordinate (Y) at (1.5,1.9);\n"
            "\\coordinate (Z) at (-1.6,1.8);\n"
            "\\draw[line width=1pt] (O)--(X) (O)--(Y) (O)--(Z);\n"
            "\\fill (O) circle (1pt) node[below] {$O$};\n"
            "\\node[right] at (X) {$x$};\n"
            "\\node[above right] at (Y) {$y$};\n"
            "\\node[above left] at (Z) {$z$};\n"
            "\\end{tikzpicture}\n"
            "\\end{center}"
        )
        
        noidungcauhoi = (
            "Trên cùng một nửa mặt phẳng bờ chứa tia $Ox$, vẽ hai tia $Oy$ và $Oz$ sao cho $\\widehat{xOy} = %s^\\circ$ và $\\widehat{xOz} = %s^\\circ$ (như hình vẽ).%s"
            % (g1, g2, hinh_ve)
        )
        
        da_a_d = "\\True Hai góc $\\widehat{xOy}$ và $\\widehat{xOz}$ là hai góc bù nhau"
        da_a_s = "Hai góc $\\widehat{xOy}$ và $\\widehat{xOz}$ là hai góc phụ nhau"
        lg_a = (
            "Ta có $\\widehat{xOy} + \\widehat{xOz} = %s^\\circ + %s^\\circ = 180^\\circ$, nên hai góc $\\widehat{xOy}$ và $\\widehat{xOz}$ là hai góc bù nhau."
            % (g1, g2)
        )
        
        da_b_d = "\\True Hai góc $\\widehat{xOy}$ và $\\widehat{xOz}$ không phải là hai góc kề bù"
        da_b_s = "Hai góc $\\widehat{xOy}$ và $\\widehat{xOz}$ là hai góc kề bù"
        lg_b = (
            "Hai góc $\\widehat{xOy}$ và $\\widehat{xOz}$ có cạnh chung là $Ox$, nhưng hai cạnh còn lại là $Oy$ và $Oz$ cùng nằm trên một nửa mặt phẳng bờ $Ox$ (không phải hai tia đối nhau) nên chúng không kề nhau, do đó không phải là hai góc kề bù."
        )
        
        da_c_d = "\\True Tia $Oy$ nằm giữa hai tia $Ox$ và $Oz$"
        da_c_s = "Tia $Oz$ nằm giữa hai tia $Ox$ và $Oy$"
        lg_c = (
            "Trên cùng một nửa mặt phẳng bờ chứa tia $Ox$, vì $\\widehat{xOy} < \\widehat{xOz}$ ($%s^\\circ < %s^\\circ$) nên tia $Oy$ nằm giữa hai tia $Ox$ và $Oz$."
            % (g1, g2)
        )
        
        da_d_d = "\\True Số đo góc $\\widehat{yOz}$ bằng $%s^\\circ$" % hieu
        da_d_s = "Số đo góc $\\widehat{yOz}$ bằng $%s^\\circ$" % (hieu + 20)
        lg_d = (
            "Vì tia $Oy$ nằm giữa hai tia $Ox$ và $Oz$ nên $\\widehat{xOy} + \\widehat{yOz} = \\widehat{xOz} \\Rightarrow \\widehat{yOz} = \\widehat{xOz} - \\widehat{xOy} = %s^\\circ - %s^\\circ = %s^\\circ$."
            % (g2, g1, hieu)
        )
        
        while True:
            chon_a = random.choice([da_a_d, da_a_s])
            chon_b = random.choice([da_b_d, da_b_s])
            chon_c = random.choice([da_c_d, da_c_s])
            chon_d = random.choice([da_d_d, da_d_s])
            if 1 <= sum("\\True" in x for x in [chon_a, chon_b, chon_c, chon_d]) <= 3:
                break

    content = (
        "\\begin{minipage}{\\textwidth}\n"
        "\\begin{ex}\n" +
        str(noidungcauhoi) + "\n"
        "\\choiceTFn\n"
        "{" + str(chon_a) + "}\n"
        "{" + str(chon_b) + "}\n"
        "{" + str(chon_c) + "}\n"
        "{" + str(chon_d) + "}\n"
        "\\loigiai{\n"
        "\\begin{enumEX}[a)]{1}\n"
        "\\item " + str(lg_a) + "\n"
        "\\item " + str(lg_b) + "\n"
        "\\item " + str(lg_c) + "\n"
        "\\item " + str(lg_d) + "\n"
        "\\end{enumEX}}\n"
        "\\end{ex}\n\\end{minipage}\n\n"
    )
    return content
