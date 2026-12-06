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

def bt_dang9_p2_b1_c3_hh7(self):
    # Dạng 9: Hai tia phân giác của hai góc kề bù vuông góc với nhau
    lisdang = ['1']
    dang = random.choice(lisdang)
    
    if dang == '1':
        xoy = random.choice([50, 60, 70, 80, 100, 110, 120])
        yoz = 180 - xoy
        moy = xoy // 2
        yon = yoz // 2
        
        hinh_ve = (
            "\\begin{center}\n"
            "\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n"
            "\\coordinate (O) at (0,0);\n"
            "\\coordinate (X) at (-2.5,0);\n"
            "\\coordinate (Z) at (2.5,0);\n"
            "\\coordinate (Y) at (0.8,2.1);\n"
            "\\coordinate (M) at (-1.5,1.8);\n"
            "\\coordinate (N) at (1.8,1.5);\n"
            "\\draw[line width=1pt] (X)--(Z) (O)--(Y) (O)--(M) (O)--(N);\n"
            "\\fill (O) circle (1pt) node[below] {$O$};\n"
            "\\node[left] at (X) {$x$};\n"
            "\\node[right] at (Z) {$z$};\n"
            "\\node[above] at (Y) {$y$};\n"
            "\\node[above left] at (M) {$m$};\n"
            "\\node[above right] at (N) {$n$};\n"
            "\\end{tikzpicture}\n"
            "\\end{center}"
        )
        
        noidungcauhoi = (
            "Cho hai góc kề bù $\\widehat{xOy}$ và $\\widehat{yOz}$ với $\\widehat{xOy} = %s^\\circ$. Vẽ tia $Om$ là tia phân giác của $\\widehat{xOy}$, tia $On$ là tia phân giác của $\\widehat{yOz}$ (như hình vẽ).%s"
            % (xoy, hinh_ve)
        )
        
        da_a_d = "\\True $\\widehat{mOy} = %s^\\circ$ và $\\widehat{yOn} = %s^\\circ$" % (moy, yon)
        da_a_s = "$\\widehat{mOy} = %s^\\circ$ và $\\widehat{yOn} = %s^\\circ$" % (yon, moy)
        lg_a = (
            "Vì $\\widehat{xOy}$ và $\\widehat{yOz}$ kề bù nên $\\widehat{yOz} = 180^\\circ - %s^\\circ = %s^\\circ$.\\\\"
            "Do $Om, On$ lần lượt là tia phân giác của $\\widehat{xOy}$ và $\\widehat{yOz}$ nên $\\widehat{mOy} = \\dfrac{1}{2}\\widehat{xOy} = %s^\\circ$ và $\\widehat{yOn} = \\dfrac{1}{2}\\widehat{yOz} = %s^\\circ$."
            % (xoy, yoz, moy, yon)
        )
        
        da_b_d = "\\True Tia $Oy$ nằm giữa hai tia $Om$ và $On$"
        da_b_s = "Tia $Om$ nằm giữa hai tia $Oy$ và $On$"
        lg_b = (
            "Vì $\\widehat{xOy}$ và $\\widehat{yOz}$ kề bù nên hai tia $Om, On$ nằm trên hai nửa mặt phẳng đối nhau bờ chứa tia $Oy$, do đó tia $Oy$ nằm giữa hai tia $Om$ và $On$."
        )
        
        da_c_d = "\\True Số đo góc $\\widehat{mOn}$ luôn bằng $90^\\circ$ dù góc $\\widehat{xOy}$ thay đổi"
        da_c_s = "Số đo góc $\\widehat{mOn}$ phụ thuộc vào số đo ban đầu của góc $\\widehat{xOy}$"
        lg_c = (
            "Ta có $\\widehat{mOn} = \\widehat{mOy} + \\widehat{yOn} = \\dfrac{1}{2}\\widehat{xOy} + \\dfrac{1}{2}\\widehat{yOz} = \\dfrac{1}{2}(\\widehat{xOy} + \\widehat{yOz}) = \\dfrac{1}{2} \\cdot 180^\\circ = 90^\\circ$. Vậy $\\widehat{mOn}$ không phụ thuộc vào số đo ban đầu của góc $\\widehat{xOy}$."
        )
        
        da_d_d = "\\True Hai đường thẳng chứa hai tia $Om$ và $On$ vuông góc với nhau"
        da_d_s = "Hai đường thẳng chứa hai tia $Om$ và $On$ tạo với nhau một góc $60^\\circ$"
        lg_d = (
            "Vì hai đường thẳng chứa hai tia $Om$ và $On$ cắt nhau tại $O$ và tạo thành góc vuông $\\widehat{mOn} = 90^\\circ$ nên chúng vuông góc với nhau."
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
