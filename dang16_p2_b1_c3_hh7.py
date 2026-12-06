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

def bt_dang16_p2_b1_c3_hh7(self):
    # Dạng 16 (Ứng dụng thực tế): Góc mở của chiếc kéo cắt giấy
    lisdang = ['1']
    dang = random.choice(lisdang)
    
    if dang == '1':
        g_mo = random.choice([28, 32, 36, 38, 42, 44, 48])
        g_ke = 180 - g_mo
        tang = random.choice([10, 12, 14, 16])
        g_moi = g_mo + tang
        
        hinh_ve = (
            "\\begin{center}\n"
            "\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n"
            "\\coordinate (O) at (0,0);\n"
            "\\coordinate (L1) at (2.4,0.8);\n"
            "\\coordinate (L2) at (2.4,-0.8);\n"
            "\\coordinate (T1) at (-2.1,-0.7);\n"
            "\\coordinate (T2) at (-2.1,0.7);\n"
            "\\draw[line width=1pt] (T1)--(L1) (T2)--(L2);\n"
            "\\fill (O) circle (1pt) node[above] {$O$};\n"
            "\\node[right] at (L1) {Lưỡi $1$};\n"
            "\\node[right] at (L2) {Lưỡi $2$};\n"
            "\\node[left] at (T2) {Tay cầm $1$};\n"
            "\\node[left] at (T1) {Tay cầm $2$};\n"
            "\\end{tikzpicture}\n"
            "\\end{center}"
        )
        
        noidungcauhoi = (
            "Khi mở một chiếc kéo cắt giấy, hai lưỡi kéo và hai tay cầm tạo thành hình ảnh hai đường thẳng cắt nhau tại chốt ốc $O$ (như hình vẽ). Tại một thời điểm, góc mở giữa hai lưỡi kéo là $%s^\\circ$.%s"
            % (g_mo, hinh_ve)
        )
        
        da_a_d = "\\True Góc giữa hai tay cầm của chiếc kéo cũng có số đo bằng $%s^\\circ$" % g_mo
        da_a_s = "Góc giữa hai tay cầm của chiếc kéo có số đo bằng $%s^\\circ$" % g_ke
        lg_a = (
            "Góc giữa hai tay cầm và góc giữa hai lưỡi kéo là hai góc đối đỉnh tại chốt ốc $O$ nên chúng bằng nhau và cùng bằng $%s^\\circ$."
            % g_mo
        )
        
        da_b_d = "\\True Góc tạo bởi một lưỡi kéo và phần tay cầm đối diện của lưỡi kia là $%s^\\circ$" % g_ke
        da_b_s = "Góc tạo bởi một lưỡi kéo và phần tay cầm đối diện của lưỡi kia là $%s^\\circ$" % g_mo
        lg_b = (
            "Góc tạo bởi một lưỡi kéo và phần tay cầm đối diện của lưỡi kia kề bù với góc mở của hai lưỡi kéo nên có số đo bằng $180^\\circ - %s^\\circ = %s^\\circ$."
            % (g_mo, g_ke)
        )
        
        da_c_d = "\\True Nếu mở kéo rộng thêm để góc giữa hai lưỡi kéo tăng thêm $%s^\\circ$ thì góc giữa hai tay cầm cũng tăng thêm $%s^\\circ$" % (tang, tang)
        da_c_s = "Nếu mở kéo rộng thêm để góc giữa hai lưỡi kéo tăng thêm $%s^\\circ$ thì góc giữa hai tay cầm giảm đi $%s^\\circ$" % (tang, tang)
        lg_c = (
            "Vì góc giữa hai tay cầm luôn bằng góc giữa hai lưỡi kéo (hai góc đối đỉnh) nên khi góc giữa hai lưỡi kéo tăng thêm $%s^\\circ$ (lên $%s^\\circ$) thì góc giữa hai tay cầm cũng tăng thêm $%s^\\circ$."
            % (tang, g_moi, tang)
        )
        
        da_d_d = "\\True Khi hai lưỡi kéo mở vuông góc với nhau thì cả bốn góc tại chốt ốc $O$ đều bằng $90^\\circ$"
        da_d_s = "Khi hai lưỡi kéo mở vuông góc với nhau thì góc giữa hai tay cầm bằng $180^\\circ$"
        lg_d = (
            "Khi hai đường thẳng cắt nhau tạo thành một góc vuông ($90^\\circ$) thì ba góc còn lại tại giao điểm $O$ cũng đều bằng $90^\\circ$."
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
